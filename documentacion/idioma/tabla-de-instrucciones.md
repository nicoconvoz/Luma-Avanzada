# Tabla de instrucciones de Janax

> Tarjeta de consulta. La versión normativa, con los errores de cada instrucción y su referencia al intérprete, es la
> [sección 5 del capítulo 01](../especificacion/01-idioma-janax.md#5-instrucciones). Esta tabla se arma a partir de ella:
> la semántica es la misma, palabra por palabra, y se le agrega qué hace cada una dicho en castellano.

Janax tiene **29 instrucciones**. Cada una ocupa exactamente **4 bytes**. Hay **16 registros** de 64 bits, de `j0` a `j15`.

## Cómo se lee una instrucción

Una palabra de 32 bits, guardada de menor a mayor (little-endian):

| Bits | Campo | Qué es |
|---|---|---|
| 0 a 7 | `op` | cuál instrucción es |
| 8 a 11 | `rd` | registro destino (en los saltos condicionales, el registro que se prueba) |
| 12 a 15 | `ra` | primer registro de origen, o la base de una dirección |
| 16 a 31 | `imm` | un número de 16 bits, o un salto, o en las de tres registros el segundo origen `rb` (bits 16 a 19) |

```
w = op | (rd << 8) | (ra << 12) | ((imm & 0FFFFh) << 16)
```

Ejemplo: `jadd j3, j1, j2` es `op = 02h`, `rd = 3`, `ra = 1`, `rb = 2`, o sea la palabra `00021302h`.

Los saltos son relativos a la instrucción siguiente y se cuentan en instrucciones, no en bytes: alcanzan 32.767 hacia
adelante y 32.768 hacia atrás.

## Las 29, por lo que hacen

### Cuentas

| Código | Se escribe | Qué hace | Exactamente |
|---|---|---|---|
| 02h | `jadd rd, ra, rb` | Suma dos registros. | `R[rd] = R[ra] + R[rb]` |
| 03h | `jsub rd, ra, rb` | Resta dos registros. | `R[rd] = R[ra] - R[rb]` |
| 04h | `jmul rd, ra, rb` | Multiplica dos registros. | `R[rd] = 64 bits bajos de R[ra] × R[rb]` |
| 05h | `jdiv rd, ra, rb` | Divide dos registros, con signo. Dividir por cero da 0, no rompe. | Cociente con signo truncado hacia cero; si `R[rb] = 0`, `R[rd] = 0`; si `R[rb] = −1`, `R[rd] = −R[ra]` (por lo tanto `MIN / −1 = MIN`). |
| 06h | `jshl rd, ra, rb` | Corre los bits a la izquierda: cada lugar multiplica por 2. | `R[rd] = R[ra] << (R[rb] & 63)` |
| 07h | `jshr rd, ra, rb` | Corre los bits a la derecha, rellenando con ceros: cada lugar divide por 2. | Desplazamiento lógico a la derecha por `R[rb] & 63` |
| 08h | `jsar rd, ra, rb` | Corre los bits a la derecha conservando el signo. | Desplazamiento aritmético a la derecha por `R[rb] & 63` |
| 09h | `jand rd, ra, rb` | Se queda con los bits que están prendidos en los dos. | `R[rd] = R[ra] AND R[rb]` (bit a bit) |
| 0Ah | `jor rd, ra, rb` | Junta los bits prendidos de cualquiera de los dos. | `R[rd] = R[ra] OR R[rb]` |
| 0Bh | `jxor rd, ra, rb` | Deja prendidos los bits en que los dos difieren. | `R[rd] = R[ra] XOR R[rb]` |

### Números

| Código | Se escribe | Qué hace | Exactamente |
|---|---|---|---|
| 01h | `jldi rd, imm` | Pone un número chico en un registro (de −32.768 a 32.767). | `R[rd] = sext16(imm)` |
| 0Fh | `jshi rd, imm` | Corre el registro 16 bits y le agrega 16 bits nuevos: así se arma un número grande, de a pedazos, después de un `jldi`. | `R[rd] = (R[rd] << 16) OR zext16(imm)` |

### Memoria

| Código | Se escribe | Qué hace | Exactamente |
|---|---|---|---|
| 10h | `jld rd, ra, imm` | Lee de la memoria una palabra de 8 bytes. | `a = R[ra] + sext16(imm)`; `R[rd] = M64[a]` |
| 11h | `jst rd, ra, imm` | Guarda en la memoria una palabra de 8 bytes. | `a = R[ra] + sext16(imm)`; `M64[a] = R[rd]` |
| 12h | `jldb rd, ra, imm` | Lee de la memoria un solo byte. | `a = R[ra] + sext16(imm)`; `R[rd] = zext8(M8[a])` |
| 13h | `jstb rd, ra, imm` | Guarda en la memoria un solo byte. | `a = R[ra] + sext16(imm)`; `M8[a] = R[rd] & 0FFh` |
| 1Ah | `jldadd rd, ra, imm` | Suma el registro a una palabra de la memoria, la guarda y se queda con la suma: cuenta mientras mira. | `a = R[ra] + sext16(imm)`; `t = M64[a] + R[rd]`; `M64[a] = t`; `R[rd] = t` |
| 1Bh | `jldx rd, ra, rb` | Lee la palabra número `rb` de una tabla que empieza en `ra`. | `a = R[ra] + (R[rb] << 3)`; `R[rd] = M64[a]` |

### Saltos

| Código | Se escribe | Qué hace | Exactamente |
|---|---|---|---|
| 0Ch | `jjmp destino` | Salta siempre a otro lugar del programa. | `pc = pc + sext16(imm)` |
| 0Dh | `jjz rd, destino` | Salta si el registro vale cero. | Si `R[rd] = 0`: `pc = pc + sext16(imm)` |
| 0Eh | `jjnz rd, destino` | Salta si el registro no vale cero. | Si `R[rd] ≠ 0`: salta |
| 18h | `jjn rd, destino` | Salta si el registro es negativo. | Si `R[rd] < 0` (con signo): salta |
| 19h | `jjnn rd, destino` | Salta si el registro no es negativo (el cero cuenta). | Si `R[rd] >= 0` (con signo; el cero no es negativo): salta |

### Rutinas

| Código | Se escribe | Qué hace | Exactamente |
|---|---|---|---|
| 14h | `jcall destino` | Llama a una rutina: recuerda dónde volver y salta. | Apila la vuelta `pc`; `pc = pc + sext16(imm)` |
| 15h | `jret` | Vuelve de la rutina al lugar desde donde la llamaron. | Desapila la vuelta y continúa en ella; si la vuelta viene de un `jcall0`, pone en 0 el registro que ese `jcall0` indicó ([5.7](#57-llamadas-y-pila-de-retorno)). |
| 1Ch | `jcall0 rd, destino` | Llama a una rutina y, cuando vuelve, deja un registro en cero. | Igual que `jcall`, pero el `jret` que vuelve de esta llamada pone `R[rd] = 0` |

### Hablar con afuera

| Código | Se escribe | Qué hace | Exactamente |
|---|---|---|---|
| 16h | `jsys rd, ra` | Le pide algo al sistema Janax OS (abrir un archivo, dibujar, lanzar un proceso…). | Sólo en Janax OS ([5.8](#58-jsys-janax-os)). En el escalón 0 es código inválido. |
| 17h | `jhost rd, ra` | Le pide algo a la máquina anfitriona, por su ventana. | `R[rd] = respuesta del anfitrión al bloque en R[ra]` ([sección 7](#7-protocolo-de-la-ventana-al-anfitrión-jhost)) |

### Terminar

| Código | Se escribe | Qué hace | Exactamente |
|---|---|---|---|
| 00h | `jhalt` | Termina el programa. Lo que quedó en `j0` es su resultado. | Termina; resultado `R[0]`. |

## Todas, en orden de código

| Código | Se escribe | Formato | Exactamente |
|---|---|---|---|
| 00h | `jhalt` | `F_NONE` | Termina; resultado `R[0]`. |
| 01h | `jldi rd, imm` | `F_RI` | `R[rd] = sext16(imm)` |
| 02h | `jadd rd, ra, rb` | `F_RRR` | `R[rd] = R[ra] + R[rb]` |
| 03h | `jsub rd, ra, rb` | `F_RRR` | `R[rd] = R[ra] - R[rb]` |
| 04h | `jmul rd, ra, rb` | `F_RRR` | `R[rd] = 64 bits bajos de R[ra] × R[rb]` |
| 05h | `jdiv rd, ra, rb` | `F_RRR` | Cociente con signo truncado hacia cero; si `R[rb] = 0`, `R[rd] = 0`; si `R[rb] = −1`, `R[rd] = −R[ra]` (por lo tanto `MIN / −1 = MIN`). |
| 06h | `jshl rd, ra, rb` | `F_RRR` | `R[rd] = R[ra] << (R[rb] & 63)` |
| 07h | `jshr rd, ra, rb` | `F_RRR` | Desplazamiento lógico a la derecha por `R[rb] & 63` |
| 08h | `jsar rd, ra, rb` | `F_RRR` | Desplazamiento aritmético a la derecha por `R[rb] & 63` |
| 09h | `jand rd, ra, rb` | `F_RRR` | `R[rd] = R[ra] AND R[rb]` (bit a bit) |
| 0Ah | `jor rd, ra, rb` | `F_RRR` | `R[rd] = R[ra] OR R[rb]` |
| 0Bh | `jxor rd, ra, rb` | `F_RRR` | `R[rd] = R[ra] XOR R[rb]` |
| 0Ch | `jjmp destino` | `F_T` | `pc = pc + sext16(imm)` |
| 0Dh | `jjz rd, destino` | `F_RT` | Si `R[rd] = 0`: `pc = pc + sext16(imm)` |
| 0Eh | `jjnz rd, destino` | `F_RT` | Si `R[rd] ≠ 0`: salta |
| 0Fh | `jshi rd, imm` | `F_RI` | `R[rd] = (R[rd] << 16) OR zext16(imm)` |
| 10h | `jld rd, ra, imm` | `F_RRI` | `a = R[ra] + sext16(imm)`; `R[rd] = M64[a]` |
| 11h | `jst rd, ra, imm` | `F_RRI` | `a = R[ra] + sext16(imm)`; `M64[a] = R[rd]` |
| 12h | `jldb rd, ra, imm` | `F_RRI` | `a = R[ra] + sext16(imm)`; `R[rd] = zext8(M8[a])` |
| 13h | `jstb rd, ra, imm` | `F_RRI` | `a = R[ra] + sext16(imm)`; `M8[a] = R[rd] & 0FFh` |
| 14h | `jcall destino` | `F_T` | Apila la vuelta `pc`; `pc = pc + sext16(imm)` |
| 15h | `jret` | `F_NONE` | Desapila la vuelta y continúa en ella; si la vuelta viene de un `jcall0`, pone en 0 el registro que ese `jcall0` indicó ([5.7](#57-llamadas-y-pila-de-retorno)). |
| 16h | `jsys rd, ra` | `F_RR` | Sólo en Janax OS ([5.8](#58-jsys-janax-os)). En el escalón 0 es código inválido. |
| 17h | `jhost rd, ra` | `F_RR` | `R[rd] = respuesta del anfitrión al bloque en R[ra]` ([sección 7](#7-protocolo-de-la-ventana-al-anfitrión-jhost)) |
| 18h | `jjn rd, destino` | `F_RT` | Si `R[rd] < 0` (con signo): salta |
| 19h | `jjnn rd, destino` | `F_RT` | Si `R[rd] >= 0` (con signo; el cero no es negativo): salta |
| 1Ah | `jldadd rd, ra, imm` | `F_RRI` | `a = R[ra] + sext16(imm)`; `t = M64[a] + R[rd]`; `M64[a] = t`; `R[rd] = t` |
| 1Bh | `jldx rd, ra, rb` | `F_RRR` | `a = R[ra] + (R[rb] << 3)`; `R[rd] = M64[a]` |
| 1Ch | `jcall0 rd, destino` | `F_RT` | Igual que `jcall`, pero el `jret` que vuelve de esta llamada pone `R[rd] = 0` |
| 1Dh a FFh | — | — | No definidos: el programa termina con código 1 |

Notación: `R[x]` es el registro x; `M64[a]` la palabra de 8 bytes en la dirección `a`; `M8[a]` un byte; `sext16` extiende
un número de 16 bits con su signo; `zext` lo extiende con ceros; `pc` es el índice de la instrucción siguiente.

## Formatos

| Formato | Se escribe | Ejemplo |
|---|---|---|
| `F_NONE` | `mnem` | `jret` |
| `F_RI` | `mnem rd, número` | `jldi j1, 64` |
| `F_RRR` | `mnem rd, ra, rb` | `jadd j3, j1, j2` |
| `F_T` | `mnem destino` | `jjmp fin` |
| `F_RT` | `mnem rd, destino` | `jjz j1, fin` |
| `F_RRI` | `mnem rd, ra, número` | `jld j1, j6, 8` |
| `F_RR` | `mnem rd, ra` | `jsys j1, j2` |

## Lo que no son instrucciones

El ensamblador ofrece unas construcciones que se arman con las de arriba ([capítulo 01, sección 6](../especificacion/01-idioma-janax.md#6-construcciones-de-ensamblado)):

| Se escribe | En qué se convierte |
|---|---|
| `jwhile r` … `jwend` | un `jjmp` al chequeo y, al final, un `jjnz r` que vuelve al cuerpo: repite mientras `r` no sea cero |
| `jwhilez r` … `jwend` | lo mismo con `jjz`: repite mientras `r` sea cero |
| `jwcheck` | marca dónde empieza la condición dentro del while; no emite nada |
| `jfirst r, tamaño` | el primer pedido de un proceso: `jldi` (y `jshi` si el tamaño es grande) más `jsys`, para que el sistema le arme su memoria |

## Lo que conviene saber antes de usarlas

- La memoria de 8 bytes se lee y se escribe **alineada**: la dirección tiene que ser múltiplo de 8. Los bytes sueltos, en cualquier lugar.
- No hay instrucción para comparar: **la diferencia es la respuesta**. Se resta y se salta con `jjz`, `jjnz`, `jjn` o `jjnn`.
- Las llamadas usan una pila de vueltas aparte, que el programa no puede leer ni pisar.
- Un programa no puede escribir su propio código mientras corre.
- Los registros no tienen dueño para la máquina. Por costumbre del proyecto, `j14` vale siempre 0 (sirve de base para direcciones fijas) y `j15` es el puntero de la pila de datos: arranca en el tope de la memoria y crece hacia abajo.
