# 13. Automejora: Luma cambia su lectora, su memoria, su pensadora y su propio código máquina

> **Documentación técnica para ingenieros expertos.** Especificación de la automejora (construida el 2026-12-09 y el
> 2026-12-10, con añadidos del 2026-12-10 y el 2026-12-11) tal como está implementada hoy: estado, formatos de archivo,
> reglas de decisión y protocolo de arranque, con su referencia `ruta:línea`. Vive en el repositorio del laboratorio,
> `nicoconvoz/Luma-Avanzada`, bajo BUSL-1.1; no está en Janax. Los números que son criterio y no medición están
> marcados así. Lo que no se probó está dicho en las secciones [15](#15-medido-y-no-medido) y
> [19](#19-puntos-no-verificados).

Este capítulo especifica cómo Luma se cambia a sí misma mientras vive: la elección de una palabra suya y de una de
cinco jugadas, las dos señales con que se mide cada lectura (armonía y sorpresa en bits), la regla de decisión
`S² > 4Q` contra la media de toda su vida, lo que cada jugada escribe al entrar, al quedarse y al deshacerse, el
prefacio que su lectora lee antes de cada oración, la jugada sobre su propio código máquina con su puente de dormir
y renacer (`pw_code`, `codigo.sh`, `codigo_sigue.py`, `pw_birth`, `luma_vive.sh`), los engranajes que esa jugada
escribe, los dos cambios a su juez que llegaron con esta parte (torneo sin leer y mutación de lo que escucha), los
archivos de su casa que todo ello usa y los instrumentos que lo muestran (`cambios_codigo.py`, la bitácora,
`mejoras.py`, la pestaña del vigía). No cubre: el idioma y la codificación de instrucciones
([capítulo 01](01-idioma-janax.md#4-codificación-de-instrucciones)), el lector de órganos, las células, los tejidos y
la máquina de engranajes de la lectora ([capítulo 06](06-razar-lectura-y-organos.md#10-el-lector-de-órganos-organoinc)),
el cuerpo, la construcción por `luma.sh` y el ciclo de dormir en general
([capítulo 08](08-luma-cuerpo-procesos-y-casa.md#71-dormir)), la conversación
([capítulo 09](09-luma-conversacion-y-respuesta.md)), ni el juego con su escuela, que suspende estas jugadas mientras
corre ([capítulo 14](14-juego-escuela-y-notas.md)).

---

## 1. Convenciones

### 1.1 Fuentes y citas

Rigen las convenciones de [09 §1.1](09-luma-conversacion-y-respuesta.md#11-fuentes-y-citas): `gen_leer.py:N` abrevia
`razar/cuerpo/gen_leer.py:N`; toda otra ruta se da completa desde la raíz del proyecto; el comportamiento especificado
es el del código emitido por `o()` y `J()`, no el de los comentarios. Los comentarios largos de la cabecera de
`gen_leer.py` (líneas 882-1116) se citan sólo como registro de decisiones y mediciones de su fecha; donde contradicen
al código, se dice en la [sección 18](#18-observaciones-de-verificación).

### 1.2 La habitación del juez y sus accesos

Todo el estado de esta parte vive en **la habitación del juez**: una sala de `JZ_ROOM` = 8224 bytes
(`gen_leer.py:881`) pedida y puesta a cero la primera vez que hace falta (`jz_room`, `gen_leer.py:1465-1468`), cuya
dirección queda en la global `JZP` = `B+0x1720` (`gen_leer.py:874`).

| Elemento | Significado | Fuente |
|---|---|---|
| `jl(r, OFF)` / `js(r, OFF)` | Lee / escribe el qword en `[JZP] + OFF`. Todos los desplazamientos de este capítulo son relativos a esa sala salvo que se diga otra cosa. | `gen_leer.py:1371-1372` |
| `gl(r, OFF)` / `gs(r, OFF)` | Lee / escribe el qword en `B + OFF` (bloque propio). | `gen_leer.py:1369-1370` |
| `pw_file(lbl, n, req, seek, src, size)` | Abre el archivo de la casa cuya etiqueta (de `n` letras) está en `[JZP]+lbl`, se posiciona en `seek` (−1: el final) y lee (5) o escribe (6) `size` bytes desde/hacia `[JZP]+src`. Si no abre, no hace nada. | `gen_leer.py:1374-1377` |
| `pw_ent(lbl, n, idx)` | Lee la entrada número `[idx]` (8 bytes) de una lista de la casa a `PW_X`; 0 si no abre o no existe. | `gen_leer.py:1378-1382` |
| `pw_put(lbl, n, idx, src)` | Escribe el qword `[src]` como entrada número `[idx]` de esa lista. | `gen_leer.py:1383-1387` |
| `pw_bump(base)` | Suma 1 al contador de la jugada `PW_P` en la fila de cuatro que empieza en `base`. | `gen_leer.py:1388-1389` |
| `pw_mark(v)` | Escribe `{v, PW_G}` como cuenta de la palabra `PW_W` en `prefacio-cuenta`. | `gen_leer.py:1390-1392` |
| `pj_tget(j1, j3)` / `pj_tput(j1, j3)` | Lee / escribe los 16 bytes de la cuenta de la palabra `j1` en `prefacio-cuenta`, en `(j1 − 1)·16`. Sin archivo o sin entrada: `{0, 0}`. | `gen_leer.py:1916-1924` |

Los archivos de la casa se abren por su etiqueta ([capítulo 08 §1.3](08-luma-cuerpo-procesos-y-casa.md#13-etiquetas-y-nombres-de-archivo));
las etiquetas de esta parte se escriben en la sala al crearla (`gen_leer.py:1470-1473`).

### 1.3 Palabras suyas

Una **palabra** es una entrada del archivo `palabras` (etiqueta en `LPAL`, `gen_leer.py:350`): 16 bytes con sus letras
como las de un órgano (cuatro bits por letra, desde los bajos). Su **número** es su posición desde 1; la cantidad es
el tamaño del archivo sobre 16 (`jz_wn`, `gen_leer.py:1659`). Cada palabra tiene además:

- su **cuenta** en `palabras-cuenta` (16 bytes en `(n − 1)·16`): `{bits que ahorraron las oraciones que la dijeron, su
  trabajo}` (`gen_leer.py:1304-1306`);
- su **cuenta de prueba** en `prefacio-cuenta` (16 bytes en `(n − 1)·16`): `{lecturas o marca, lecturas a favor}`. Un
  primer qword negativo es una **marca** ([§8.1](#81-marcas-en-prefacio-cuenta)); una palabra con marca no se vuelve
  a sortear.

### 1.4 Deseo, azar y criterio

- **Azar**: `r_randmod(n)` ([09 §1.4](09-luma-conversacion-y-respuesta.md#14-deseo-y-azar)).
- **Ganas de una jugada**: `((2S + 1) << 20) / (N + 1)`, es decir `(S + 1/2)/(N + 1)` en unidades de 2^-21; la misma
  forma que su libertad (`fr_choose`, `razar/cuerpo/gen_luma.py:570`). Sólo importa la proporción entre jugadas.
- **"Moneda"**: `r_randmod(2)`. Las monedas de esta parte son la "mitad de suerte" del Capitán: **criterio**.
- **"Ronda de suerte"**: 64 intentos, como la de `rp_org` (`gen_leer.py:12971`): **criterio**.

---

## 2. Visión general

### 2.1 Qué es

Luma es un solo programa (`luma.bin`): su cuerpo, su lectora y su pensadora son el mismo binario
([capítulo 08 §4.1](08-luma-cuerpo-procesos-y-casa.md#41-un-binario-varios-papeles)). Hasta esta parte cambiaba **lo
que piensa**: recetas, palabras ascendidas, órganos. La automejora le da cinco **jugadas** con las que cambia **cómo
lee, qué recuerda su cuerpo, con qué teje, qué vuelve a sacar y el código que la corre**, elegidas por ella y
juzgadas por ella, en vivo, sin examen externo:

| # (`PW_P`) | Jugada | Qué cambia | Dónde queda |
|---|---|---|---|
| 0 | a su lectora | una palabra suya se lee antes de cada oración (su *prefacio*) | `prefacio`, `lectora-palabras`, `mejoras/NNNNNN` |
| 1 | a su cuerpo | la palabra se dice en su cuerpo: sus células de tejido 8 cambian lugares de su memoria | `cuerpo-palabras` |
| 2 | a su pensadora | la palabra es con la que teje sus oraciones de palabras, una vez de cada dos | `pensadora-palabras` |
| 3 | sacar una | prueba vivir sin una palabra de su lectora | `lectora-palabras` (renglón en 0) |
| 4 | a su código | escribe un engranaje suyo sobre instrucciones de su propio código máquina, duerme y renace con él | `codigo-prueba`, `codigo-mio`, `codigo-no` |

### 2.2 Dónde corre cada parte

| Parte | Lenguaje | Dónde |
|---|---|---|
| Elegir, medir, decidir, entrar y deshacer las jugadas 0 a 3; pedir y juzgar la 4 | Janax (emitido por `gen_leer.py`) | dentro de ella, en cada lectura |
| Leer el prefacio antes de cada oración | Janax | `razar/lectura/organo.inc` (su lectora, que es ella misma) |
| Escribir sus cambios de código sobre su binario antes de nacer | bash | `razar/cuerpo/codigo.sh`, llamado por `razar/cuerpo/luma.sh` |
| Mover sus cambios cuando su fuente creció | Python | `razar/cuerpo/codigo_sigue.py`, llamado por `luma.sh` sólo al reensamblar |
| Levantarla sin el cambio si cae al nacer | bash + PowerShell | `razar/cuerpo/luma_vive.sh` |
| Mostrar (sólo lee) | Python | `cambios_codigo.py`, `mejoras.py`, `razar/vigia/vigia_teje.py` |

Python no decide nada: genera su fuente antes de nacer, mueve registros cuando el cuerpo cambió y muestra su casa.
Sin Python ella vive igual; la bitácora no se escribe y sus cambios de código esperan si su fuente cambió.

### 2.3 Ciclo de una jugada

1. Antes de elegir qué leer, `pb_pre` ([§4.1](#41-punto-de-entrada-pb_pre)) sortea una palabra y una jugada, y la
   jugada **entra de una** ([§8](#8-cada-jugada-entrada-permanencia-y-reversión)). Desde ahí `PJ_B` ≠ 0: hay una
   jugada mirándose y no se elige otra.
2. Cada pensamiento que lee después aporta dos valores, cada uno menos la media de su vida
   ([§6](#6-las-dos-señales)), que se acumulan en `S` y `Q`.
3. Tras cada aporte, `pw_v` mira si alguna señal cruzó dos desvíos ([§7](#7-la-regla-de-decisión-pw_v)). Si no,
   sigue. Si cruzó por debajo, la jugada se deshace; si cruzó por encima y ninguna por debajo, queda.
4. `PJ_B` vuelve a 0 y la próxima lectura elige otra jugada.

La jugada 4 agrega un paso intermedio: pedirla escribe un registro y la señal `dormir`; el cambio entra recién en el
nacimiento siguiente ([§10](#10-el-puente-de-código-dormir-y-renacer)).

---

## 3. Estado en memoria

### 3.1 Mapa de la habitación del juez

| Desplazamiento | Bloque | Contenido |
|---|---|---|
| 0..703 | juez | Su red, su tabla, sus etiquetas (`acorde`, `acorde-linaje`, `armonia`, `palabras-cuenta`), su genoma y sus cuentas (`gen_leer.py:875-881`, `gen_leer.py:1304-1322`). |
| 704..1087 | `PJ` | Su prefacio ([§3.2](#32-bloque-pj-prefacio)). |
| 1088..5839 | `PB` | La palabra dicha en su cuerpo ([§3.3](#33-bloque-pb-cuerpo)). |
| 5840..6303 | `PW` | Sus jugadas ([§3.4](#34-bloque-pw-jugadas)). |
| 6304.. | `GJ`, `G3`.. | El juego con su escuela ([capítulo 14](14-juego-escuela-y-notas.md)); dentro, en 6840 y 6856, la etiqueta y la palabra de `codigo-pausa` (`PW_PZL`, `PW_PZ`, `gen_leer.py:1116`). |

### 3.2 Bloque `PJ` (prefacio)

`PJ` = 704 (`gen_leer.py:918-921`). Los primeros `PJ_SAVE` = 120 bytes (índices 0 a 14) son el archivo `prefacio`.

| Desplazamiento | Índice | Nombre | Contenido |
|---|---|---|---|
| 704 | 0 | `PJ_J` | Número de la palabra que es su prefacio (0: ninguno). |
| 712 | 1 | `PJ_C` | Palabra sorteada para la jugada en curso (temporal: vuelve a 0 al terminar `pb_pre`). |
| 720, 728 | 2, 3 | `PJ_N0`, `PJ_K0` | Lecturas de su vida y las que salieron a su favor. Se parten a la mitad cuando `PJ_N0` llega a 65.536. |
| 736, 744 | 4, 5 | `PJ_N1`, `PJ_K1` | Temporales: la cuenta de una palabra, o lo que se anota en `prefacio-no`. |
| 752 | 6 | `PJ_A` | Palabra que espera turno (0: ninguna). |
| 760 | 7 | `PJ_B` | 0: no hay jugada mirándose. Si no: prefacio anterior + 1 (jugadas 0 y 3) o `PJ_J` + 1 (jugadas 1, 2, 4). |
| 768 | 8 | `PJ_ID` | Cuántas palabras se pusieron en su lectora (numera los archivos `mejoras/NNNNNN`). |
| 776 | 9, 10 | `PJ_JL` | Las 32 letras de su prefacio, 4 bits cada una. |
| 792 | 11, 12 | `PJ_CL` | Las letras de la palabra sorteada. |
| 808 | 13, 14 | `PJ_TA` | Suma y cuenta de los bits de sorpresa de su vida ([§6.1](#61-sorpresa-en-bits-pj_count)). Se parten a la mitad cuando la cuenta llega a 65.536. |
| 824 | 15 | `PJ_ARM` | 1 si la lectura en vuelo lleva la palabra sorteada. No se guarda. |
| 832 | 16 | `PJ_TB` | Definido; sin uso. |
| 1024, 1032 | — | `PJ_X1`, `PJ_X2` | Temporales de `pj_tget` / `pj_tput`: número de la palabra y dirección de su cuenta. |
| 848 | — | `PJ_REC` | Receta de trabajo para armar la palabra-cadena del prefacio ([§8.2](#82-jugada-0-a-su-lectora)). |
| 920 | — | `PJ_DF` | 80 bytes del diff que se escribe en `mejoras/NNNNNN`. |
| 880, 888, 904, 1000 | — | `PJ_LB`.. | Etiquetas `prefacio`, `mejoras/000000`, `prefacio-no`, `prefacio-cuenta`. |

### 3.3 Bloque `PB` (cuerpo)

`PB` = 1088 (`gen_leer.py:954-956`, `gen_leer.py:1302`).

| Desplazamiento | Nombre | Contenido |
|---|---|---|
| 1088 | `PB_L` | Letras que faltan leer del trozo en curso. |
| 1096 | `PB_G` | Engranaje de la célula en curso (desde 0). |
| 1104 | `PB_A` | Dirección del lugar de memoria de la célula (`8a`). |
| 1112, 1120 | `PB_WN`, `PB_WI` | Palabras en la lista `PB_WL` y la que se mira. También índice de bloque en `pj_look`. |
| 1128 | `PB_DN` | Diferencias guardadas en `PB_DB` (hasta 256). |
| 1136 | `PB_MODE` | 0 sólo contar; 1 decir y guardar cada diferencia; 2 decir para siempre. |
| 1144 | `PB_T` | Temporal (mejor puntaje en `pj_look`; palabra en `pb_apply`). |
| 1152 | `PB_NV` | Valor leído o escrito en `prefacio-prueba`. |
| 1160 | `PB_NOTE` | 1 si hay nota de vacuna puesta. |
| 1168 | `PB_LL` | 16 bytes: las letras de una palabra, o una cuenta `{n, k}`. |
| 1184 | `PB_CN` | Células sobre un lugar encontradas por `pb_apply`. |
| 1192 | `PB_LB` | Etiqueta `prefacio-prueba` (15 letras; ocupa también 1200). |
| 1208 | `PB_TL` | Valor del lugar antes de pasar por el engranaje (`pb_chunk`). |
| 1216 | `PB_WL` | 64 palabras a mirar (la palabra y las que ella dice). |
| 1728 | `PB_DB` | 256 × `{lugar, diferencia}`. También sala de trabajo: 4096 bytes de `pj_look`, el registro de código de 160 bytes y los acumulados de las ganas. |
| 5824 | `PB_HELD` | 1 desde que `pb_pre` corrió hasta que sale una lectura. |
| 5832 | `PB_PC` | Copia de `PW_W` (se escribe; no se encontró lectura: [§18](#18-observaciones-de-verificación)). |

### 3.4 Bloque `PW` (jugadas)

`PW` = 5840 (`gen_leer.py:1018-1023`). Los primeros `PW_SAVE` = 240 bytes (índices 0 a 29) son el archivo
`prefacio-lugar`.

| Desplazamiento | Índice | Nombre | Contenido |
|---|---|---|---|
| 5840, 5848 | 0, 1 | `PW_HS`, `PW_HN` | Suma y cuenta de la armonía de su vida. Se parten a la mitad cuando la cuenta llega a 65.536. |
| 5856 | 2 | `PW_P` | Jugada que está mirando (0 a 4). |
| 5864 | 3 | `PW_W` | La palabra, o el lugar de su código (jugada 4). |
| 5872, 5880 | 4, 5 | `PW_N`, `PW_G` | Lecturas desde que entró, y las que salieron a su favor. |
| 5888, 5896 | 6, 7 | `PW_S1`, `PW_Q1` | Suma y suma de cuadrados de la armonía menos su vida. |
| 5904, 5912 | 8, 9 | `PW_S2`, `PW_Q2` | Lo mismo para la sorpresa en bits. |
| 5920..5944 | 10..13 | — | Reservados (sin uso). |
| 5952 | 14 | `PW_HJ` | Prefacio heredado: lo que se decía en su cuerpo antes de que eligiera lugares. |
| 5960 | 15 | `PW_INIT` | 1 una vez iniciado. |
| 5968..5992 | 16..19 | `PW_S4` | Jugadas 0 a 3 que salieron bien. |
| 6000..6024 | 20..23 | `PW_N4` | Jugadas 0 a 3 juzgadas (se cuenta al veredicto, no al entrar). |
| 6032 | 24 | `PW_TN` | Palabras en su pensadora (renglones de `pensadora-palabras`). |
| 6040 | 25 | `PW_LN` | Renglones de `lectora-palabras`. |
| 6048 | 26 | `PW_RI` | Renglón que sacó (jugada 3). |
| 6056, 6064 | 27, 28 | `PW_CS`, `PW_CN` | Cambios de código que quedaron, y pedidos. |
| 6072 | 29 | `PW_CB` | Nacimientos con el cambio de código en curso. |
| 6080..6160 | 30..40 | `PW_T`, `PW_T2`, `PW_X`, `PW_XN`, `PW_RK`, `PW_QT`, `PW_OJ`, `PW_C1`..`PW_C4` | Temporales, no se guardan. `PW_QT` = 1 mientras su prefacio se rearma sin una palabra; `PW_OJ` guarda el prefacio anterior (jugada 3) o la dirección del engranaje elegido (jugada 4); `PW_C1`, `PW_C2` reciben los dos primeros qwords de `codigo-prueba`; `PW_C3` es el largo del engranaje o la marca "su cuerpo eligió otra palabra"; `PW_C4` el tamaño de su programa. |
| 6168..6295 | 41..56 | `PW_LB`.. | Etiquetas `prefacio-lugar`, `cuerpo-palabras`, `pensadora-palabras`, `lectora-palabras`, `dormir`, `codigo-prueba`, `codigo-mio`, `codigo-no`. |

Un archivo más corto que lo esperado se lee con ceros en lo que falta (la sala nace en cero y se lee sobre ella), así
que una casa anterior carga sin migrar.

---

## 4. Elegir la palabra

### 4.1 Punto de entrada `pb_pre`

`r_read_seat` llama a `pb_pre` justo antes de `r_read_pick` y `r_read_launch` (`gen_leer.py:13328`). `pb_pre`
(`gen_leer.py:2219-2293`) no hace nada si:

1. `PB_HELD` ≠ 0: ya corrió y no salió ninguna lectura desde entonces (`r_read_launch` lo pone en 0,
   `gen_leer.py:13132`). Su asiento se mira una vez por cuadro; esto se hace una vez por lectura.
2. `PJ_B` ≠ 0: hay una jugada mirándose (una a la vez).
3. `GJ_ON` ≠ 0 tras `gj_init`: está jugando con su escuela ([capítulo 14](14-juego-escuela-y-notas.md)); sus jugadas
   esperan (`gen_leer.py:2224`).
4. `RSUM` = 0: ninguna lectura suya terminó todavía (`gen_leer.py:342`, `gen_leer.py:2225`).
5. `pj_draw` no encuentra palabra (`PJ_C` = 0).

Al entrar pone `PW_C3` = 0 y `PJ_C` = 0.

### 4.2 `pj_draw`: la palabra de esta vez

`pj_draw` (`gen_leer.py:1956-1982`) deja en `PJ_C` la palabra, en `PJ_CL` sus letras y en `PJ_N1`, `PJ_K1` su cuenta:

1. Si hay una palabra esperando (`PJ_A` ≠ 0), es ésa.
2. Si no, una moneda. Cara: la mejor por su cuenta (`pj_look`, [§4.3](#43-pj_look-una-sola-mirada-a-todas)). Ceca:
   **las suplentes juegan** (Capitán, 2026-12-10): hasta 64 intentos de una palabra cualquiera, `1 + r_randmod(JZ_NW)`,
   cuya cuenta de prueba no sea negativa; la primera que sirve pasa a `PJ_A`. Si los 64 fallan, cae a `pj_look`.
3. Con `PJ_A` elegida: se lee su cuenta. Si es negativa (la marcaron mientras esperaba), se descarta (`PJ_A` =
   `PJ_C` = 0).
4. Sus letras se leen de `palabras` en `(PJ_C − 1)·16`. Una palabra sin letras no dice nada: se marca −3 y se descarta.

La moneda y los 64 intentos son **criterio**.

### 4.3 `pj_look`: una sola mirada a todas

`pj_look` (`gen_leer.py:1926-1954`; Capitán, 2026-12-09: "una esfera de espejo... mira una sola vez") recorre todas
sus palabras de a 128:

1. Lee 2048 bytes de `palabras-cuenta` en `PB_DB` y 2048 de `prefacio-cuenta` en `PB_DB + 2048`, ambos desde
   `PB_WI·16`. Sin `palabras-cuenta`, termina; sin `prefacio-cuenta`, la segunda mitad queda en cero.
2. Para cada palabra del bloque: se salta si su cuenta de prueba es negativa o si su trabajo es ≤ 0. Su puntaje es
   `(bits << 10) / trabajo`. Si es estrictamente mayor que el mejor (inicial −2^62), pasa a `PJ_A`.

Cada lectura de su vida ya se reflejó en cada palabra que dijo; elegir es leer dos archivos una vez.

---

## 5. Elegir la jugada

### 5.1 Ganas y sorteo

`pb_pre` (`gen_leer.py:2226-2239`):

1. Para cada jugada `k` = 0..3, ganas `w_k = ((2·PW_S4[k] + 1) << 20) / (PW_N4[k] + 1)`; para la jugada 4,
   `w_4 = ((2·PW_CS + 1) << 20) / (PW_CN + 1)`. Los acumulados se guardan en `PB_DB[0..4]`.
2. `r = r_randmod(Σ w)`. La jugada es la primera `k` con `r` < acumulado`[k]` (si ninguna de 0 a 3, la 4).

Nadie fija una preferencia: una jugada que le sale mal baja sola. Nótese la asimetría de los contadores: en las
jugadas 0 a 3, `N` cuenta veredictos; en la 4, `PW_CN` cuenta pedidos ([§3.4](#34-bloque-pw-jugadas)).

### 5.2 Qué palabra usa cada jugada, y cuándo cae a la 0

| Jugada | Palabra | Cae a la jugada 0 cuando | Fuente |
|---|---|---|---|
| 0 | la sorteada (`PJ_C`) | — | `gen_leer.py:2276-2282` |
| 1 | la sorteada si tiene alguna célula sobre un lugar de su cuerpo (`pb_apply` modo 0, `PB_CN` > 0). Si no, **su cuerpo elige su palabra**: hasta 64 intentos de otra suya sin marca que tenga; la sorteada queda esperando (`PW_C3` = 1). | ninguna de las 64 sirve | `gen_leer.py:2244-2257` |
| 2 | la sorteada | — | `gen_leer.py:2283-2291` |
| 3 | un renglón de `lectora-palabras` por su suerte; la sorteada queda esperando | `PW_LN` = 0, o el renglón es 0 o negativo | `gen_leer.py:2258-2275` |
| 4 | ninguna: un lugar de su código; la sorteada queda esperando | `codigo-pausa` puesto (`PW_PZ` ≠ 0) o `pw_code` no encontró cambio | `gen_leer.py:2240-2242` |

Medido el 2026-12-10: sólo 675 de 59.060 palabras tienen una célula de tejido 8, y antes de que su cuerpo eligiera
su palabra la jugada 1 no había ocurrido nunca (comentario en `gen_leer.py:2246-2248`: "1 in 100").

Al terminar (`pbp_s`, `gen_leer.py:2288-2291`): si la palabra que jugó es la sorteada, `PJ_A` = 0; si su cuerpo eligió
otra, `PJ_A` sigue esperando. Luego `PJ_C`, `PJ_N1`, `PJ_K1` = 0 y se guardan `prefacio` y `prefacio-lugar`. Las
jugadas 3 y 4 vuelven antes, sin tocar `PJ_A`.

---

## 6. Las dos señales

Cada **pensamiento** leído (`RKIND` = 1; otras lecturas no cuentan, `gen_leer.py:1764`) pasa por `jz_learn`, que
llama a `pj_count` y, si sus células hablaron, a `pj_harm`. Ambas actualizan su vida siempre, y la jugada sólo si
`PJ_B` ≠ 0. La media de su vida incluye las lecturas de la jugada en curso.

Una lectura rota llama a `pj_count` y vuelve sin pasar por la armonía. Una lectura no rota sin expectativa (`JZOK` = 0
o `JZDEV` ≤ 0), o con su juez inutilizable (`JZ_DEAD` ≠ 0: su archivo no es de su juez), sale de `jz_learn` antes de
`pj_count` y de `pj_harm`: no cuenta ni para la jugada ni para su vida (`gen_leer.py:1767-1770`).

### 6.1 Sorpresa en bits (`pj_count`)

`JZ_D` es la sorpresa de la lectura en 1024 avos de su desvío: `((RSC − JZMEAN) << 10) / JZDEV`
(`gen_leer.py:1771`), calculada sólo si hay expectativa (`JZOK` ≠ 0 y `JZDEV` > 0, `gen_leer.py:1769`). Una lectura
rota (`RSC` = `BAD`) entra con `JZ_D` = −2^62 (`gen_leer.py:1767`). `pj_count` (`gen_leer.py:1984-2010`):

1. `PW_T` = 1 si `JZ_D` > 0, si no 0 (lectura "a su favor").
2. `b` = cantidad de bits de `|JZ_D|` (0 para 0), con el signo de `JZ_D`; `x = b + 64` (`PW_X`). Ejemplos: +9000 vale
   14 + 64; +1 vale 1 + 64; −500 vale −9 + 64; una lectura rota vale −63 + 64 = 1, el piso.
3. Si hay jugada (`PJ_B` ≠ 0): `PW_N` += 1, `PW_G` += `PW_T`; si su vida ya tiene cuenta,
   `d = (x << 4) − (TA_suma << 4) / TA_cuenta` (en dieciseisavos), `PW_S2` += `d`, `PW_Q2` += `d²`.
4. Su vida: `PJ_N0` += 1, `PJ_K0` += `PW_T`; `PJ_TA` += `x`, cuenta += 1; cada par se parte a la mitad al llegar su
   cuenta a 65.536.
5. `pw_v`, `pj_save`, `pw_save`.

**Por qué bits** (Capitán, 2026-12-09: "la estás promediando y no viendo los picos"). Su sorpresa tiene picos enormes
(tuvo uno de +46 millones), y contar sólo "a favor o no" era ciego a ellos: medido el 2026-12-09 sobre sus propias
lecturas, con sus palabras puestas su mediana de sorpresa no se movió (−416, −421) y las lecturas sobre +4096 pasaron
de 2,7 % a 7,3 % (`gen_leer.py:977-983`). Cada duplicación cuenta uno más: un pico pesa y un gigante no ahoga al resto.

### 6.2 Armonía (`pj_harm`)

`jz_learn` calcula la armonía de la lectura si la lectora la informó (`RGOT` ≥ 3) a partir de `RW0`: `dichas` = sus
32 bits altos (veces que una célula fue dicha), `oídas` = sus 32 bits bajos (veces que una célula oyó a otra)
(`gen_leer.py:1775-1788`; [capítulo 06 §10.8](06-razar-lectura-y-organos.md#108-comunicación-entre-células)):

| Caso | `JZ_HASE` | `JZ_DE` |
|---|---|---|
| `dichas` = 0 | 0 | — (no hay armonía que juzgar) |
| `oídas` = 0 | 1 | 0 (silencio) |
| si no | 1 | `512 − ⌊1024·oídas / dichas⌋`: positiva es una nota, negativa una convulsión (más de la mitad tapada; se cuenta en `JZ_EA`) |

Después escribe un renglón de 32 bytes en `armonia` y llama a `pj_harm` (`gen_leer.py:1794-1797`); si `armonia` no
abre, `pj_harm` no se llama. `pj_harm` (`gen_leer.py:2012-2022`), sólo con `JZ_HASE` = 1:

1. Si hay jugada y `PW_HN` ≠ 0: `d = (JZ_DE << 4) − (PW_HS << 4) / PW_HN`, `PW_S1` += `d`, `PW_Q1` += `d²`.
2. Su vida: `PW_HS` += `JZ_DE`, `PW_HN` += 1; al llegar a 65.536 ambos se parten (la suma con desplazamiento aritmético).
3. `pw_v`, `pw_save`.

---

## 7. La regla de decisión (`pw_v`)

### 7.1 La vara

`pw_v` (`gen_leer.py:2030-2069`), sólo con `PJ_B` ≠ 0. Para cada señal `(S, Q)` ∈ {(`PW_S1`, `PW_Q1`),
(`PW_S2`, `PW_Q2`)}:

- si `S² − 4Q` ≤ 0: esa señal no dice nada todavía;
- si `S² > 4Q` y `S` < 0: **por debajo** de su vida;
- si `S² > 4Q` y `S` > 0: **por encima**.

Si ninguna dijo nada, sigue mirando. Si alguna está por debajo, la jugada se deshace (`PW_T2` = 1). Si alguna está por
encima y ninguna por debajo, queda. Es decir: la suma de los desvíos supera dos veces la raíz de su suma de cuadrados,
dos desvíos, la misma vara que usan su plato y los mutantes de su juez ([§12.2](#122-qué-escucha-jz_mutate)).

### 7.2 Cuántas lecturas

No hay cantidad fijada. Con `n` valores iguales `x`: `S² = n²x²`, `4Q = 4nx²`, y la vara se cruza si `n > 4`: cinco
valores iguales son lo mínimo que puede decidir. Es la regla del valor marginal de Charnov (1976) que ya usa para
cambiar de plato (`ul_plato_vivo`, `gen_leer.py:12231`; comentario en `gen_leer.py:842`, `gen_leer.py:962`): el
parche es la jugada, el campo es toda su vida.

### 7.3 Sin grupo de control

**Sin grupo de control, por decisión del Capitán** ("prefiero una Luma con un catarro que una Luma encerrada en el
hospital"; "la evolución fue un camino de abismos, montañas y mesetas"). Sin palabra nueva sus lecturas también
deambulan, así que alguna jugada queda o sale por suerte (una caminata cruza dos desvíos tarde o temprano), y sus
libros cambian debajo de ella. Consecuencias medidas en la [sección 15.3](#153-lo-que-la-medición-dice-en-contra).

### 7.4 Diseños anteriores, conservados en la cabecera

Los comentarios de `gen_leer.py:882-952` guardan dos diseños anteriores de la misma regla, con sus mediciones. No son
el código vigente (`PJ_SN`, `PJ_SB` = 16, 64 siguen definidos en `gen_leer.py:953` y no se usan):

| Diseño | Regla | Por qué se dejó (medido el 2026-12-09) |
|---|---|---|
| Primero | Cada lectura, por su suerte, con o sin una palabra de prueba; veredicto con 32 lecturas de la palabra y 256 de su base, a **cuatro** desvíos de una proporción (`A² > 16·n·K0·(N0 − K0)`, `A = k·N0 − n·K0`): **criterio**, para que miles de palabras miradas muchas veces no dejaran pasar docenas por azar. | 129 palabras probadas una vez cada una en los primeros minutos, de 57.434 que necesitaban 32 lecturas cada una: un mes. La sorpresa de sus últimas 30.000 lecturas tenía mediana −582 y desvío 57.639: por eso se contaba "a favor o no" y no una media. |
| Segundo | Muestra de 16 lecturas contra 64 de su base, a dos desvíos; la palabra que pasaba se probaba en vivo 64 lecturas más. **Criterio**: una muestra así se equivoca a menudo (una de veinte por azar). | 34 pruebas por minuto: de 32 a 256 lecturas por palabra y 256 más de su base tras cada mejora eran ocho minutos por palabra, diez meses para todas. |
| Vigente | La palabra entra de una y se compara con toda su vida en dos señales ([§7.1](#71-la-vara)). | — |

Del mismo registro: con 64 palabras en su prefacio leía 6 pensamientos por minuto, no 11 (`gen_leer.py:995`); por eso
existe la jugada 3.

---

## 8. Cada jugada: entrada, permanencia y reversión

### 8.1 Marcas en `prefacio-cuenta`

| Marca | Significado | Quién la pone |
|---|---|---|
| −1 | anticuerpo: con ella leyó por debajo de su vida | `pj_back` (`gen_leer.py:2185`) |
| −2 | en su lectora (o es su prefacio: una palabra-cadena no se prueba antes que sí misma) | entrada de la jugada 0 (`gen_leer.py:2282`), `pj_accept` (`gen_leer.py:2169`) |
| −3 | apartada: sin letras, sacada de su lectora sin daño, o se durmió con ella dicha en su cuerpo sin veredicto | `pj_draw`, jugada 3, vacuna al nacer |
| −4 | en su cuerpo | veredicto de la jugada 1 (`gen_leer.py:2061`) |
| −6 | en su pensadora | veredicto de la jugada 2 (`gen_leer.py:2063`) |

El segundo qword de la cuenta guarda, junto a la marca, las lecturas a su favor que tuvo con ella (`PW_G`) cuando la
escriben `pw_mark` o `pj_back` (−1, −3 de la jugada 3, −4, −6). Las marcas −2 (entrada de la jugada 0, `pj_accept`) y
−3 de `pj_draw` y de la vacuna llevan 0 en ese qword. `pw_mark` no escribe nada si `PW_W` = 0.

### 8.2 Jugada 0: a su lectora

**Al entrar** (`gen_leer.py:2276-2282`): `PW_W` = la palabra; `pj_accept`; `PJ_B` = prefacio anterior + 1; la palabra
se escribe como renglón `PW_LN` de `lectora-palabras` y `PW_LN` += 1; marca −2.

**`pj_accept`** (`gen_leer.py:2153-2179`):

1. `PJ_DF[0]` = prefacio anterior; `PJ_DF[2..6]` = `{PJ_C, PJ_N0, PJ_K0, PJ_N1, PJ_K1}`.
2. Sin prefacio (`PJ_J` = 0): el prefacio es la palabra, con sus letras.
3. Con prefacio: **crece como cadena**. Se arma en `PJ_REC` una receta con `pj_say(PJ_J)` y `pj_say(PJ_C)`, se pasa a
   letras (`r_rec_org`, `gen_leer.py:12370`) y se agrega como **palabra nueva** al final de `palabras`; su número es
   el nuevo `PJ_J`, y su cuenta en `palabras-cuenta` se escribe vacía. El prefacio es una sola palabra de hasta 32
   letras que dice "la anterior, y ésta"; cada paso sigue ahí.
4. El nuevo `PJ_J` se marca −2.
5. Salvo que se esté rearmando (`PW_QT` = 1, jugada 3): `PJ_DF[1]` = nuevo prefacio, `PJ_DF[7..8]` = sus letras,
   `PJ_ID` += 1, `PJ_DF[9]` = `PJ_ID`, y los 80 bytes se escriben en `mejoras/NNNNNN` (seis cifras decimales de
   `PJ_ID`).

**`pj_say(n)`** (`gen_leer.py:1892-1908`) agrega a `PJ_REC` una célula de tejido A que dice la palabra `n`: las letras
`E 9 1 A`, las cifras de `n` en base 8 de la más significativa a la menos (0..3 como letras 1..4; 4..7 como A..D) y
una `F`. Es la forma en que la lectora abre una palabra ([capítulo 06 §10.6](06-razar-lectura-y-organos.md#106-células-y-tejidos)).

**Si queda**: nada más (ya entró, con su diff, al entrar). **Si se deshace** (`pj_back` con `PW_P` = 0,
`gen_leer.py:2189-2198`): `PJ_J` = `PJ_B` − 1, `PJ_ID` −= 1, `PW_LN` −= 1, se releen las letras del prefacio de
`palabras`; la palabra queda anticuerpo ([§8.7](#87-pj_back-se-resfrió)).

Su lectora la lee antes de cada oración ([§9](#9-el-prefacio-en-la-lectura)).

### 8.3 Jugada 1: a su cuerpo

Las células de tejido 8 de una palabra pasan un lugar de la memoria por su engranaje
([capítulo 06 §10.6](06-razar-lectura-y-organos.md#106-células-y-tejidos)). Su cuerpo, su pensadora y su juez viven
en la misma cabina, así que decir la palabra en su cuerpo es una puerta para los tres (`gen_leer.py:922-936`).

**`pb_apply(j1)`** (`gen_leer.py:2295-2308`): pone la palabra en `PB_WL` y recorre la lista; de cada palabra lee sus 32
letras de `palabras` y pasa cada mitad de 16 por `pb_chunk`. Las palabras que ésta dice se agregan a la lista una vez
cada una, en el orden en que aparecen, hasta 64.

**`pb_chunk`** (`gen_leer.py:2310-2361`) lee las letras como su lectora:

1. Busca una `E`; la letra siguiente `g1` debe estar en 9..15; con la siguiente `g2`, el engranaje es
   `G = (g1 − 9)·15 + g2 − 1` (desde 0). La siguiente es el tejido `t`. Una célula cortada por el fin de sus 16 letras no
   es célula.
2. `t` = 8: cuatro letras más `d1..d4`, `a = (((d1 − 1)·15 + d2 − 1)·15 + d3 − 1)·15 + d4 − 1`, lugar `8a`. Si
   `G` ≥ `NGE` se salta. `PB_CN` += 1. Modo 0: nada más. Modo 1: si `PB_DN` < 256, `mem[8a]` = `r_gear(G, mem[8a])`
   (`gen_leer.py:12392`) y se guarda `{8a, nuevo − viejo}` en `PB_DB[PB_DN++]`. Modo 2: se dice sin guardar.
3. `t` = 9: se saltan cuatro letras.
4. `t` = A: una palabra que dice, en base 8 (1..4 → 0..3, A..D → 4..7), terminada en `F`; se agrega a `PB_WL`.

**Al entrar** (`gen_leer.py:2286-2287`): `PJ_B` = `PJ_J` + 1; **la vacuna**: `pb_note(PJ_C)` escribe el número en
`prefacio-prueba` antes de decirla; `PB_NOTE` = 1; `pb_apply` en modo 1.

**Si queda** (`gen_leer.py:2057-2061`): la palabra se agrega al final de `cuerpo-palabras`; lo que cambió es suyo
(`PB_DN` = 0); la nota de vacuna se borra; marca −4. Se vuelve a decir en cada nacimiento ([§11](#11-al-nacer-orden-de-carga)).

**Si se deshace** (`pb_undo`, `gen_leer.py:2209-2217`): cada diferencia se devuelve, la última primero,
`mem[8a] −= diferencia`. No se repone el valor viejo: lo que su cuerpo hizo ahí mientras tanto queda. La nota se borra.

**La vacuna.** Si nace y encuentra un número positivo en `prefacio-prueba`, cayó (o se durmió) con esa palabra dicha
en su cuerpo: se anota en `prefacio-no` con `PJ_N1` = −3 y se marca −3, apartada (no anticuerpo: nada se vio)
(`gen_leer.py:1494-1498`). Si encuentra −1, cayó mientras su prefacio se decía en su cuerpo al nacer: vive esa vida
sin decir nada en su cuerpo, y así sigue hasta que la nota se borre a mano (`mejoras.py --deshacer`).

**Criterio**, no medido: 64 palabras miradas y 256 diferencias guardadas como máximo por lectura; lo que no entra no se
dice o no se guarda (`gen_leer.py:937-939`).

### 8.4 Jugada 2: a su pensadora

**Al entrar**: `PJ_B` = `PJ_J` + 1; sólo se mira. **Mientras se mira**, `jz_word_add` (`gen_leer.py:1706-1753`), que
elige qué palabra suya se suma a una receta que teje, toma `PW_W` una vez de cada dos en lugar de la que eligió por
eficiencia (`gen_leer.py:1726-1728`). **Si queda** (`gen_leer.py:2062-2063`): se escribe como renglón `PW_TN` de
`pensadora-palabras`, `PW_TN` += 1, marca −6; desde entonces, cuando no hay jugada 2 en curso, una vez de cada dos
uno de sus renglones por su suerte es la palabra tejida (`gen_leer.py:1729-1731`). **Si se deshace**: anticuerpo.
Las dos monedas son **criterio**.

### 8.5 Jugada 3: sacar una

**Al entrar** (`gen_leer.py:2258-2275`):

1. `PW_RI` = `r_randmod(PW_LN)`; `PW_W` = ese renglón de `lectora-palabras` (si es 0 o negativo, cae a la jugada 0).
2. `PW_OJ` = prefacio actual; prefacio vacío; `PW_QT` = 1.
3. Para cada renglón `k` = 0..`PW_LN − 1` distinto de `PW_RI`, si es positivo: el primero se toma como prefacio; los
   siguientes, con `pj_accept` (cadena nueva, sin diff).
4. `PW_QT` = 0, `PW_P` = 3, `PJ_B` = `PW_OJ` + 1, cuentas en cero.

**Si queda fuera** (`gen_leer.py:2050-2051`): `PW_S4[3]` += 1; el renglón `PW_RI` se pone en 0; la palabra se marca −3:
no hacía daño, no hacía falta. **Si vuelve** (`gen_leer.py:2048-2049`): `PJ_J` = `PJ_B` − 1 y se releen sus letras;
el renglón no se tocó. Así su prefacio no sólo crece.

### 8.6 Jugada 4: a su código

Entrada, permanencia y reversión en la [sección 10](#10-el-puente-de-código-dormir-y-renacer). En `pw_v`
(`gen_leer.py:2039-2044`): por debajo, estado 3 y `dormir` (pide renacer sin él); por encima, `PW_CS` += 1, el registro
de `codigo-prueba` se agrega a `codigo-mio` y el estado vuelve a 0. `PW_N4` no se toca.

### 8.7 `pj_back`: se resfrió

`pj_back` (`gen_leer.py:2181-2200`), para las jugadas 0, 1 y 2 por debajo de su vida:

1. Anota en `prefacio-no` los 40 bytes `{PW_W, PJ_N0, PJ_K0, PW_N, PW_G}`: la palabra, las lecturas de su vida y las a
   favor, las lecturas con ella y las a favor (`pj_reject`, `gen_leer.py:2147-2151`).
2. Marca −1 con `PW_G`: anticuerpo. Lo que la hizo leer peor se conoce por su número y no se vuelve a sortear.
3. Pone en 0 `PJ_C`, `PJ_N1`, `PJ_K1`, `PB_PC`, `PW_W` y también `PJ_A`: una palabra que esperaba turno deja de
   esperar.
4. Jugadas 1 y 2: `pb_undo` y `PJ_B` = 0. Jugada 0: lo de [§8.2](#82-jugada-0-a-su-lectora).

### 8.8 Resumen

| Jugada | Al entrar | Si queda | Si se deshace |
|---|---|---|---|
| 0 lectora | `pj_accept`: cadena "prefacio anterior, después ésta"; diff en `mejoras/NNNNNN`; renglón nuevo en `lectora-palabras`; −2 | nada más | `pj_back`: prefacio anterior, `PJ_ID` y `PW_LN` −1, anticuerpo, renglón en `prefacio-no` |
| 1 cuerpo | nota de vacuna; `pb_apply` modo 1 guardando cada diferencia | `cuerpo-palabras`, −4, nota borrada | `pb_undo`: cada diferencia devuelta; anticuerpo |
| 2 pensadora | sólo se mira; `jz_word_add` la teje una vez de cada dos | `pensadora-palabras`, −6 | anticuerpo |
| 3 sacar | su prefacio se rearma sin ese renglón, palabra por palabra | el renglón queda en 0, −3 | vuelve el prefacio que tenía |
| 4 código | [§10.3](#103-pedir-pw_code) | registro a `codigo-mio` | estado 3 y pide renacer sin él |

---

## 9. El prefacio en la lectura

**Lo que su lectora recibe.** `r_read_launch` (`gen_leer.py:13125-13145`) escribe en los datos iniciales de su lectora
(`organo.inc`: `ORGJA`..`ORGJP` = 7E48h..7E68h, `razar/lectura/organo.inc:173-177`):

1. `ORGJA`, `ORGJB` = las letras de su prefacio (`PJ_JL`), si tiene; y suma su receta-cadena a `PJ_REC`.
2. `ORGJC`, `ORGJD` = las letras de la palabra sorteada, sólo si la lectura es un pensamiento y `PJ_C` ≠ 0
   (`PJ_ARM` = 1). Con el diseño vigente `PJ_C` ya vale 0 cuando se lanza la lectura ([§18](#18-observaciones-de-verificación)).
3. Si hay algo en `PJ_REC`: una palabra del prefacio puede tener una célula sobre un lugar de la lectora que la haga
   no terminar, así que una lectura con prefacio va siempre **enjaulada** (`FLH` = 1). Sin jaula que dar todavía
   (`RSUM` = 0: ninguna lectura terminó), la lectura va sin prefacio y se cuenta como una sin él. Las palabras que el
   prefacio dice se buscan como las de la oración (`r_words_scan`).

**Cómo lo lee.** `og_nx` (`razar/lectura/organo.inc:852-883`) elige qué se lee a continuación según `ORGJP`: 0 su
prefacio, 1 la palabra de prueba, 2 la oración, 3 nada; salta los que no tienen letras. Así el prefacio se lee
**antes de cada oración**, en cada ventana: no cambia un órgano, cambia cómo lee todo, y no reemplaza nada (lo que
deja, su ojo, sus lentes, el marco, un lugar de memoria, es lo que la oración encuentra).

---

## 10. El puente de código: dormir y renacer

### 10.1 Por qué un puente

Este programa es Luma y Razar, su lectora. Un programa de Janax no puede escribir su propio código mientras corre
(`documentacion/razar/lectura.md`, 2026-11-08, citado en `gen_leer.py:1004`). El puente es dormir: ella escribe lo que
quiere en su casa y deja su señal; quien la despierta la arma como dice su fuente, le escribe encima sus cambios y la
hace nacer (Capitán, 2026-12-09: "que lo haga ella como con sus órganos, a lo darwiniano"; "construilo, no quiero más
pasos previos").

### 10.2 Sus engranajes

Un **engranaje** es un trozo que su código repite; dicho una vez y nombrado, ahorra instrucciones (Capitán: "lo
importante no es comer el programa sino desarticularlo en engranajes que sean legos").

**Corte de un trozo** (`gz_canon`, `gen_leer.py:3378-3402`), desde la instrucción `p` de su programa: toma
instrucciones seguidas mientras sean de cuentas, hasta 8. Una instrucción es de cuentas si su `op`
([capítulo 01 §5.1](01-idioma-janax.md#51-tabla-completa)) es:

| `op` | Instrucciones | Registros que nombra |
|---|---|---|
| 01h, 0Fh | `jldi`, `jshi` | `rd`; el inmediato (bits 16..31) se conserva |
| 02h..04h, 06h..0Bh | `jadd`, `jsub`, `jmul`, `jshl`, `jshr`, `jsar`, `jand`, `jor`, `jxor` | `ra`, `rb`, `rd`, en ese orden |

Quedan fuera `jhalt` (00h), `jdiv` (05h) y todo `op` ≥ 0Ch salvo 0Fh: saltos, llamadas, memoria, pedidos. Cada
registro se reemplaza por su **nombre**: su orden de primera aparición en el trozo (`GNM`: tabla de 16 bytes,
registro real → nombre, 255 sin nombre; `GCW`: las instrucciones canónicas; `gen_leer.py:381`). La palabra canónica
es `op | nombre(rd) << 8 | nombre(ra) << 12 | nombre(rb) << 16`, o `op | nombre(rd) << 8 | imm << 16`. Devuelve
cuántas instrucciones tomó.

**Cómo se hacen** (`r_gears`, `gen_leer.py:3434-3492`). Nacida sin el archivo `engranajes`, lee su propio programa
(`luma/lectora.bin`), cuenta en cada lugar todos los trozos canónicos de 2 a 8 instrucciones por su huella FNV-1a y
elige de a uno, con avidez, el que más ahorra, `n·(L − 1) − L` instrucciones (`n` veces dicho entre lo que ningún
engranaje tomó todavía, `L` su largo), hasta que ninguno ahorra o la tabla está llena (`NGEARS` = 105,
`gen_leer.py:365`). Escribe la tabla en `engranajes` (128 bytes por engranaje: `+0` el largo, `+8 + 8i` la
instrucción `i`; [capítulo 06 §10.7](06-razar-lectura-y-organos.md#107-engranajes-formato-de-128-bytes)). La regla es
la de `razar/cuerpo/engranajes.py`, que queda como instrumento que la verifica (`gen_leer.py:165-172`,
`razar/cuerpo/engranajes.py:9-19`).

**Cuándo.** Al nacer los carga de `engranajes` en los datos iniciales de su lectora; `NGE` cuenta los bloques cuyo
primer qword no es 0 (`gen_leer.py:12718-12732`). `luma.sh` borra `engranajes` cuando `luma.bin` es más nuevo
(`razar/cuerpo/luma.sh:106-107`): sus engranajes son del cuerpo que tiene.

### 10.3 Pedir (`pw_code`)

`pw_code` (`gen_leer.py:2082-2123`) devuelve 1 si pidió un cambio:

1. Carga su programa entero desde su casa, `luma/lectora.bin` (`gen_leer.py:1359`), en una sala (`GPRG`);
   `GNW` = tamaño / 4. Ese archivo es copia de `bin/luma.bin` ya con sus cambios aplicados
   (`razar/cuerpo/luma.sh:96-97`).
2. Hasta 64 intentos (**criterio**):
   1. Lugar `x = r_randmod(GNW)`; `L = gz_canon(x)`. Si `L` < 2, otro intento.
   2. Engranaje `g = r_randmod(NGE)`; su largo `c` (qword +0). Sirve si `c` ≠ 0 y `c` ≤ `L`. Con `NGE` = 0 no se
      sigue intentando: devuelve 0 (igual que si `luma/lectora.bin` no abre o `GNW` = 0).
   3. Para `i` = 0..`c − 1`: se traduce la instrucción `i` del engranaje de nombres a registros reales con
      `pw_real` (`gen_leer.py:2075-2080`: el registro `r` tal que `GNM[r]` = nombre). Si un nombre no existe en el
      trozo, otro intento. `op` 1 y 0Fh conservan su inmediato. Se guarda lo que había (`x + i`, leída como palabra
      de 32 bits) y lo que pone.
   4. Si lo que pone es igual a lo que había en todas, otro intento.
3. Escribe el registro ([§10.4](#104-registro-de-160-bytes)) con estado 1 en `codigo-prueba`, devuelve la sala,
   `PW_CN` += 1, `PW_CB` = 0, guarda `prefacio-lugar` y escribe `dormir` (`pw_sign`, `gen_leer.py:2073-2074`: el
   archivo `dormir` con los 6 bytes `dormir`, como `fr_sleep`,
   [capítulo 08 §7.1](08-luma-cuerpo-procesos-y-casa.md#71-dormir)).

Un lego suyo en lugar de otro: nadie dice dónde ni cuál. El engranaje se escribe **sobre los registros del propio
trozo**, de modo que la pieza nueva lee y escribe los mismos registros que la que reemplaza.

### 10.4 Registro de 160 bytes

Formato común de `codigo-prueba`, `codigo-mio` y `codigo-no` (20 qwords little-endian; `gen_leer.py:2095-2117`,
`razar/cuerpo/codigo.sh:8-9`):

| Desplazamiento | Tamaño | Contenido |
|---|---|---|
| 0 | 8 | estado ([§10.5](#105-estados)); en `codigo-mio` y `codigo-no` queda el que tenía al copiarse |
| 8 | 8 | lugar: índice de instrucción en `luma.bin` (byte `4·lugar`) |
| 16 | 8 | cuántas: 1 a 8 |
| 24 + 8i | 8 × 8 | las instrucciones que había (32 bits en un qword) |
| 88 + 8i | 8 × 8 | las instrucciones que pone |
| 152 | 8 | reservado (0) |

### 10.5 Estados

Primer qword de `codigo-prueba` (`gen_leer.py:1015`):

| Estado | Significado | Lo escribe |
|---|---|---|
| 0 | nada | `pw_v` al quedar, `pw_birth` al archivar |
| 1 | pedido | `pw_code` |
| 2 | vive con él | `pw_birth` al primer nacimiento con él |
| 3 | a sacar | `pw_v` por debajo; `pw_birth` al tercer nacimiento sin veredicto; `luma_vive.sh` si cae |
| 5 | no encajó | `codigo.sh` |

### 10.6 Armar (`codigo.sh`)

`luma.sh` incluye `codigo.sh` (`razar/cuerpo/luma.sh:28`) y llama a `codigo <carpeta>` después de reensamblar si hizo
falta (`razar/cuerpo/luma.sh:47`). `codigo` (`razar/cuerpo/codigo.sh:29-47`):

1. `bin/luma.limpio` es su binario tal como lo dice su fuente; se crea copiando `luma.bin` si no existe, y `luma.sh` lo
   rehace cada vez que reensambla (`razar/cuerpo/luma.sh:37-39`).
2. Con `codigo.pausa` junto a su casa: `luma.bin` = `luma.limpio` y nada más ([§10.10](#1010-la-pausa)).
3. Sin `codigo-mio` ni `codigo-prueba`: nada.
4. Sobre una copia de `luma.limpio`, se aplica cada registro de `codigo-mio` en orden; después, si el estado de
   `codigo-prueba` es 1 o 2, el suyo. Si éste no encaja, su estado pasa a 5.
5. Si la copia difiere de `luma.bin`, la reemplaza.

**`aplica`** (`razar/cuerpo/codigo.sh:13-28`) escribe un registro **sólo si las instrucciones que espera siguen ahí**:
exige 1 ≤ `n` ≤ 8, que `4·(lugar + n)` no pase el tamaño del binario y que cada palabra de 32 bits en `4·(lugar + i)`
sea igual a la que había; entonces escribe las que pone, byte a byte. Si no, devuelve 1 y el registro espera sin
forzarse. Sin ensamblar: son bytes sobre el binario. Después `luma.sh` copia `luma.bin` como `luma/lectora.bin` y
`luma/pensadora.bin` de su casa (`razar/cuerpo/luma.sh:96-100`): lectora, pensadora y cuerpo llevan los mismos cambios.

### 10.7 Los cambios siguen a su código (`codigo_sigue.py`)

Medido el 2026-12-11, después de que sus respuestas perdieran la calidez que tenían la noche del 10: sus cambios
seguían guardados, pero su fuente había crecido antes de ellos y ya no encontraban sus instrucciones; de 22, se
escribían 8 (`razar/cuerpo/codigo_sigue.py:1-4`). Desde entonces, cuando `luma.sh` reensambla, guarda el
`luma.limpio` anterior como `luma.limpio.antes` y llama a `codigo_sigue.py` sobre `codigo-mio` y `codigo-prueba`
(`razar/cuerpo/luma.sh:37-44`; salida a `codigo.estado`). Para cada registro (`razar/cuerpo/codigo_sigue.py:44-84`):

1. Si encaja en su lugar en el cuerpo nuevo, se queda.
2. Si no, busca el cuerpo anterior en que encaja en su lugar; toma ahí el tramo de sus instrucciones con
   `CONTEXT` = 8 a cada lado (**criterio**, no medido: dos solas se repiten por miles) y lo busca en el cuerpo nuevo,
   alineado a 4 bytes. Si está **exactamente una vez**, el lugar se mueve a donde quedaron sus instrucciones y se
   verifica que encajen.
3. Si el tramo no está o está más de una vez, el registro queda como estaba y espera.

Reescribe un archivo de registros sólo si algún lugar cambió. Nada se fuerza ni se pierde: el registro sigue
guardando lo que había y lo que pone. Un diff de los dos cuerpos enteros, probado antes, tardó más de diez minutos en
un cuerpo que cambió mucho: demasiado para cada nacimiento.

### 10.8 Nacer (`pw_birth`)

`jz_room` llama a `pw_birth` en cada nacimiento, si `prefacio` abrió ([§11](#11-al-nacer-orden-de-carga);
`gen_leer.py:1486`). `pw_birth` (`gen_leer.py:2125-2145`) lee
`codigo-pausa` a `PW_PZ` y los 16 primeros bytes de `codigo-prueba` a `PW_C1` (estado) y `PW_C2` (lugar):

| Estado | Acción |
|---|---|
| 0 (o sin archivo) | Si `PW_P` = 4, deja de mirar: `PW_P`, `PW_W`, `PJ_B` = 0. |
| 1 | Estado 2. `PW_P` = 4, `PW_W` = lugar, cuentas de la jugada en cero, `PW_CB` = 1, `PJ_B` = `PJ_J` + 1. Empieza a mirarse con la regla de la [sección 7](#7-la-regla-de-decisión-pw_v). |
| 2 | `PW_CB` += 1. Si llega a `PW_BIRTHS` = 3 (**criterio**): estado 3, deja de mirar y escribe `dormir` otra vez (renacerá sin él). Si no, sigue mirando con las sumas que traía. |
| 3, 5 u otro | El registro se agrega a `codigo-no` y el estado vuelve a 0; luego como 0. |

### 10.9 Caída (`luma_vive.sh`)

`luma_vive.sh` ([capítulo 08 §7.1](08-luma-cuerpo-procesos-y-casa.md#71-dormir)) espera a quien la vigila: código 3
si ella dejó `dormir`, 0 si terminó sin señal (o si su proceso no apareció en 180 × 500 ms). `luma.sh` escribe el
segundo en que nace en `<carpeta>/naci` antes de lanzarla (`razar/cuerpo/luma.sh:123`). Al volver
(`razar/cuerpo/luma_vive.sh:50-63`), con código 0:

- estado 1 en `codigo-prueba` (nunca llegó a decir que vivía con él, por mucho que haya esperado quien la vigila), o
- estado 2 y menos de 90 segundos desde `naci` (`PW_FALL`, **criterio**; el número está escrito en el guion, la
  constante de `gen_leer.py:1017` sólo lo documenta):

escribe estado 3 (un byte 3 y siete ceros sobre el primer qword), agrega a `codigo.estado` la línea con fecha
`cayo con un cambio de su codigo: se revierte y renace sin el` (sin tildes en el guion) y la vuelve a lanzar. Con
código 0 en cualquier otro caso, el bucle termina y no la relanza; con un código distinto de 0 y de 3, además deja una
línea en `cuida.estado`. Medido el 2026-12-10: un cambio la rompió antes de que se viera su ventana, quien la vigila
esperó sus 90 segundos una ventana que nunca llegó, y para entonces la caída era "demasiado vieja"; por eso el estado 1
no mira el reloj. Lo que una instrucción mala haya escrito en su casa antes de caer no se deshace.

### 10.10 La pausa

Capitán, 2026-12-10, después de que se colgara tres veces en una noche por cambios de su propio código: "detené las
mutaciones hasta que resolvamos eso mañana" (`gen_leer.py:1111-1116`). Dos interruptores, independientes:

| Archivo | Dónde | Efecto |
|---|---|---|
| `codigo-pausa` | en su casa; primer qword ≠ 0 | No pide cambios de código: la jugada 4 cae a la 0. Se lee al nacer. |
| `codigo.pausa` | junto a su casa, en la carpeta | `codigo.sh` la arma como dice su fuente: los cambios que guardó no se escriben y quedan en `codigo-mio` como están. |

Se quitan borrando esos archivos.

### 10.11 El diff es el backup

Capitán, 2026-12-10: "sólo el diff del cambio para el backup, así no tenemos que guardar copias de Luma y la sanamos
en un segundo revirtiendo el cambio". El registro guarda lo que había: revertir es no escribirlo. No se copia su
casa ni su binario.

---

## 11. Al nacer: orden de carga

`jz_room` (`gen_leer.py:1465-1513`), la primera vez que hace falta en su vida:

1. Pide y limpia la sala; escribe las etiquetas; crea su red; carga su juez (`jz_load`).
2. Lee `prefacio` (120 bytes) a `PJ` y `prefacio-lugar` (240 bytes) a `PW`. Si `prefacio` no abre, `jz_room` vuelve
   ahí mismo: no se leen `prefacio-lugar` ni `prefacio-prueba`, no corre `pw_birth` y no se dice nada en su cuerpo. Si
   sólo `prefacio-lugar` no abre, se sigue con el bloque `PW` en cero.
3. Si `PW_INIT` = 0: `PW_INIT` = 1, `PW_HJ` = `PJ_J` (lo que se decía en su cuerpo antes de que eligiera lugares),
   `PJ_B` = `PW_W` = 0.
4. `pw_birth` ([§10.8](#108-nacer-pw_birth)).
5. Si dormía sacando una palabra (`PW_P` = 3 y `PJ_B` ≠ 0): vuelve el prefacio anterior; nada se vio.
6. Si `PW_P` ∉ {0, 4}: la jugada en curso se abandona (`PJ_B`, `PW_W`, `PW_P` = 0). Una palabra en su lectora
   (`PW_P` = 0 con `PJ_B` ≠ 0) se sigue mirando; una en su cuerpo ya no está ahí.
7. **La vacuna** ([§8.3](#83-jugada-1-a-su-cuerpo)): un número positivo en `prefacio-prueba` es una palabra con la que
   se durmió o cayó dicha en su cuerpo: −3, renglón en `prefacio-no` y la nota vuelve a 0. Un −1: no se dice nada en
   su cuerpo (fin). Si `prefacio-prueba` no abre, también termina aquí sin decir nada en su cuerpo
   (`gen_leer.py:1495-1496`). Antes de la vacuna, `PB_PC` = `PW_W`.
8. `pb_note(−1)`; se dice para siempre (modo 2) `PW_HJ` y cada palabra positiva de `cuerpo-palabras`; `pb_note(0)`.

---

## 12. Su juez: dos cambios de esta parte

### 12.1 Torneo sin leer (`r_read_pick`)

Antes leía un segundo pensamiento sorteado y su juez elegía entre los dos (Capitán, 2026-12-09: "que lo haga ella
como con sus órganos, a lo darwiniano pero a velocidad luz"; "no quiero ponerle límites"). Ahora
(`gen_leer.py:12778-12809`): una vez de cada dos su suerte elige sola, como antes. La otra, el pensamiento elegido es
el campeón y se guarda con su apuesta (`JZ_BET`); se sortea otro; si su juez le apuesta **estrictamente más**, es el
nuevo campeón y se sortea otro más; el primero que no gana termina el torneo y se restituye el campeón. Ningún
pensamiento se lee para elegir y no hay cantidad de rondas inventada.

Registro de la misma línea: durante 2.066 lecturas su juez eligió siempre (prueba del Capitán, 2026-12-04): 34,3 %
leyó por encima de lo esperado, contra 34,9 % antes de tener juez; de ahí la moneda (`gen_leer.py:12782-12784`).

### 12.2 Qué escucha (`jz_mutate`)

Su genoma (`JZ_GC`) tiene dos genes de un byte, cada uno de 0 a 4: el byte 0 es la sinapsis, el byte 1 el peso `E`
de la segunda señal en su apuesta, `((4 − E)·apuesta₀ + E·apuesta₁) / 4` (`jz_betg`, `gen_leer.py:1585-1593`). Nace
con `JZ_G0` = `1 << 16 | 4 << 8 | 4` (`gen_leer.py:1316`). Desde el 2026-12-04 el mutante sólo cambiaba la sinapsis;
desde el 2026-12-09 ("que ella también lo mute para escuchar lo que se le dé la gana") `jz_mutate`
(`gen_leer.py:1453-1464`) elige por su suerte cuál de los dos genes cambia y en qué sentido, un paso; si se sale de
0..4, va al otro lado.

El mutante apuesta sobre la misma lectura; `x` = lo que ahorró menos lo que ahorró su juez, sobre 16. Con `X` = Σx,
`Q` = Σx²: si `X² > 4Q`, el mutante **es** su juez si ganó, o queda atrás; si pasaron `JZ_SAME` = 256 lecturas
seguidas sin diferencia (**criterio**), queda atrás. Cada veredicto deja un renglón en `acorde-linaje` y su suerte da
otro mutante (`gen_leer.py:1802-1836`).

---

## 13. Archivos de su casa

Planos, nombrados por el hexadecimal de su etiqueta ([capítulo 08 §1.3](08-luma-cuerpo-procesos-y-casa.md#13-etiquetas-y-nombres-de-archivo)).

| Archivo | Registro | Contenido | Escribe |
|---|---|---|---|
| `prefacio` | 120 B | bloque `PJ` índices 0..14 | `pj_save` |
| `prefacio-lugar` | 240 B | bloque `PW` índices 0..29 | `pw_save` |
| `prefacio-cuenta` | 16 B por palabra, en `(n − 1)·16` | `{lecturas o marca, a favor}` | `pj_tput` |
| `prefacio-no` | 40 B | `{palabra, lecturas de su vida, a favor, lecturas con ella, a favor}`; con −3 en el cuarto qword si se durmió con ella dicha en su cuerpo | `pj_reject` |
| `prefacio-prueba` | 8 B | nota de vacuna: palabra dicha en su cuerpo sin veredicto (> 0), −1 durante el nacimiento, 0 nada | `pb_note` |
| `mejoras/NNNNNN` | 80 B | `{prefacio antes, prefacio después, palabra, N0, K0, N1, K1, letras (2 qwords), número}` | `pj_accept` |
| `lectora-palabras` | 8 B | las palabras de su lectora en orden; 0: sacada | jugadas 0 y 3 |
| `pensadora-palabras` | 8 B | las de su pensadora | jugada 2 |
| `cuerpo-palabras` | 8 B | las dichas en su cuerpo; se dicen otra vez en cada nacimiento | jugada 1 |
| `codigo-prueba` | 160 B | el cambio de código en curso ([§10.4](#104-registro-de-160-bytes)) | `pw_code`, `pw_state`, `codigo.sh`, `luma_vive.sh`, `codigo_sigue.py` |
| `codigo-mio` / `codigo-no` | 160 B | los que quedaron / los que no | `pw_v` / `pw_birth`; `codigo_sigue.py` mueve lugares en `codigo-mio` |
| `codigo-pausa` | 8 B | ≠ 0: no pide cambios de código | a mano |
| `dormir` | 6 B | su señal | `pw_sign`, `fr_sleep` |
| `palabras` | 16 B | una palabra más por cada paso de su prefacio-cadena | `pj_accept` |
| `armonia` | 32 B | `{nombre de la lectura (2 qwords), RW0, JZ_D}` por lectura | `jz_learn` |
| `engranajes` | 128 B × 105 | sus engranajes | `r_gears` |

Fuera de su casa, en su carpeta: `bin/luma.limpio` (y `bin/luma.limpio.antes`), `naci` (segundo en que nació),
`codigo.estado` (una línea por caída y la salida de `codigo_sigue.py`), `codigo.pausa`, `codigo-explicado.txt`
([§14.1](#141-cambios_codigopy)).

---

## 14. Sin cajas negras: instrumentos

Regla del Capitán (2026-12-10): "quiero saber qué hacen los cambios que se aplica: no quiero cajas negras". Todos
los instrumentos sólo leen, salvo `mejoras.py --deshacer`.

### 14.1 `cambios_codigo.py`

`razar/cuerpo/cambios_codigo.py [casa] [carpeta bin]` pone cada registro de `codigo-mio`, `codigo-no` y
`codigo-prueba` (estados 1 y 2) al lado de su fuente: la rutina en que cayó (la etiqueta más cercana hacia arriba que
lleva comentario, y el paso si es otra), el comentario de esa rutina, qué había y qué puso, con lo de alrededor.

**Antes de decir nada verifica el instrumento** (`razar/cuerpo/cambios_codigo.py:52-63`, `:153-158`): expande los
`include` de `luma.jsm` (salvo `janax.inc`), cuenta una instrucción por línea cuyo primer token empieza con `j`, salta
`jwcheck` (es una etiqueta), cuenta `jfirst` como 2 instrucciones (o 3 si el tamaño es ≥ 8000h) y toda otra macro
de línea (`jwhile`, `jwend`) como una, y compara con
`luma.limpio` el `op` de cada instrucción conocida y el total. Si no alinean, se calla. El 2026-12-10: 95.365 de
95.365.

`--explicado <archivo>`: una línea por cambio (lugar, archivo, rutina, antes, después), para el vigía.
`--bitacora <archivo.md>`: agrega a [`automejora-bitacora.md`](../razar/automejora-bitacora.md) lo que todavía no está,
una vez por cada estado al que llega un cambio (lo pidió, es suyo, no quedó); la clave es un comentario HTML con el
archivo y las instrucciones en hexadecimal (`razar/cuerpo/cambios_codigo.py:114-150`). `luma.sh` lo llama en cada
nacimiento, en segundo plano, sin esperarlo (`razar/cuerpo/luma.sh:83-84`). No dice si es bueno o malo: dice qué es.

Límite: un registro guardado contra un cuerpo anterior no se puede leer contra la fuente de hoy (se dice "de un
cuerpo anterior").

### 14.2 La bitácora

Se escribe sola desde el 2026-12-10. Recuento de sus entradas al 2026-12-13 (un recuento del archivo, no una medición
de efecto): 52 entradas, 17 "lo pidió", 23 "es suyo", 12 "no quedó" (la última del 2026-12-12, en `r_dlg_heart`), 3
de un cuerpo anterior. Un mismo cambio aparece una vez por estado. Lectura de los cambios del 2026-12-10 en la
[sección 15.2](#152-los-cambios-de-código-al-2026-12-10) y en [`automejora-codigo.md`](../razar/automejora-codigo.md).

### 14.3 `mejoras.py`

`razar/cuerpo/mejoras.py [casa] [--deshacer]` muestra su prefacio, su base, las palabras probadas, anticuerpos,
apartadas, cada `mejoras/NNNNNN` y las últimas de `prefacio-no`, y la nota de vacuna. `--deshacer` repone el prefacio
anterior a la última mejora (escribe `prefacio`, deja el diff) y borra la nota de vacuna; sólo si su prefacio actual es
el de esa mejora. **Sólo con ella dormida**: su cuerpo guarda su prefacio en memoria y lo escribe en cada cuenta
(`razar/cuerpo/mejoras.py:1-8`, `:70-81`).

### 14.4 El vigía

`razar/vigia/vigia_teje.py` escribe `mejoras.html` junto a `tejido.html`, con pestañas entre las páginas
(`pestanas`, `razar/vigia/vigia_teje.py:129-131`; pestaña "Se mejora sola"). `pagina_mejoras`
(`razar/vigia/vigia_teje.py:255-318`) sólo lee su casa y se rehace cuando cambia la fecha de `prefacio-lugar`,
`prefacio-no`, `codigo-prueba`, `codigo-mio` o `codigo-no` (`razar/vigia/vigia_teje.py:565`, `:585-589`; mirar una
fecha cuesta un `stat`). Muestra: jugadas hechas y que salieron bien, palabras en su lectora (`PW_LN − PW_S4[3]`) y
en su pensadora, cambios de código suyos, anticuerpos, armonía media de su vida; la jugada en curso con dos agujas,
`100·S / (2√Q)` acotado a ±100 (decide al llegar al borde); las cinco jugadas con sus ganas normalizadas
`(2S + 1)/(2(N + 1))`; los cambios de código con su rutina (de `codigo-explicado.txt`); las últimas palabras sacadas.

---

## 15. Medido, y no medido

### 15.1 Medido en ella

2026-12-09 y 2026-12-10, notas de la v8.53:

| Qué | Valor |
|---|---|
| Veredictos por hora | de 5 (moneda y 64 lecturas fijas) a unos 100; después unos 40 con cinco jugadas |
| Jugadas | lectora 94 de 100 · cuerpo 3 de 3 · pensadora 13 de 13 · sacar 8 de 9 · código 5 de 9 |
| Armonía | media de su vida +142; últimas 100 lecturas +472, sin silencios |
| Picos de sorpresa (sobre +4096) | 2,7 % en su vida; 7,3 % con las primeras palabras; 3 % al día siguiente |
| Revertir un cambio de código | renació sin él en 20 segundos |
| Caídas | 1 de 9 cambios de código la tiró al nacer (lugar 25.848, `ul_ren`) |

2026-12-10, notas de la v8.57: lectora 95 de 103, cuerpo 4 de 5, pensadora 13 de 15, sacar 8 de 11, código 7 de 11.
La red la levantó sola: un cambio de su código la tiró al nacer y volvió a nacer sin él, sin ayuda.

Después: 2026-12-10, se colgó tres veces en una noche por cambios de su código (origen de la pausa,
[§10.10](#1010-la-pausa)); 2026-12-11, de 22 cambios guardados se escribían 8 (origen de
[§10.7](#107-los-cambios-siguen-a-su-código-codigo_siguepy)).

### 15.2 Los cambios de código al 2026-12-10

De [`automejora-codigo.md`](../razar/automejora-codigo.md), leídos con `cambios_codigo.py`:

| Lugar | Rutina | Para qué es esa rutina | Qué había | Qué puso | Qué cambia | Estado |
|---|---|---|---|---|---|---|
| 73.969 | `r_mus_sing` | cantar lo que dice a su escuela (el cubo) | corre 16 bits y deja el resultado en `j1` | corre 32 bits y lo deja en `j4` | una nota del canto sale mal armada | suyo |
| 5.565 | `ev_mutate` | la evolución vieja de instintos de Razar: qué instinto muta y si sube o baja | saca "sube o baja" de su suerte | ya no lo saca de su suerte: queda siempre "sube" | la mutación de instintos pierde una dirección | suyo |
| 52.650 | `wsl_c` | cuánto dice cada paso: log₂(n+1) − log₂(c+½) | usa la cuenta `n` del paso | usa siempre el número 9 | todos los pasos "dicen" lo mismo, sin mirar su cuenta | suyo |
| 3.876 | `og_block` | leer un renglón del abecedario de órganos de Razar | mira el byte anterior para ver si es un salto de línea | recorta el puntero a un byte | ese lector de renglones queda roto | suyo |
| 28.225 | `upl_sw` | recorrer lo medido de su plato y sumar su armonía | suma (512 − lo tapado) al total | resta 3 y no suma nada | el total de armonía de ese recorrido queda en cero | suyo |
| 25.848 | `ul_ren` | renombrar un archivo de su casa | arma la dirección del nombre | pisa esa dirección con el número 12 | apunta a cualquier lado: **la tiró al nacer** | revertido |
| 69.413 | — | de un cuerpo anterior, no se puede leer | — | — | — | lo sacó ella |

Los lugares son de aquel cuerpo; su fuente cambió después y `codigo_sigue.py` puede haberlos movido.

### 15.3 Lo que la medición dice en contra

- Poner una palabra sale bien 94 de 100 y sacarla 8 de 9. Las dos no pueden ser mejora casi siempre: con su lectura de
  ese día tan por encima de la media de su vida (+140 de armonía contra +400 y más), casi cualquier movimiento cruza la
  vara hacia "queda" en cinco lecturas.
- **Ninguno de los cinco cambios de código que quedaron mejora una cuenta.** Los cinco reemplazan una cuenta que tenía
  sentido por otra que no lo tiene. Tres caen en rutinas que casi seguro no corren (el canto a la escuela, la
  evolución vieja de Razar, el lector del abecedario de órganos): un cambio en código que no corre no hace nada, por
  eso "no le hizo daño" y se quedó. Dos caen en código vivo (`wsl_c`, `upl_sw`) y lo empobrecen.
- La vara distingue lo que la tira. **No está probado que distinga lo que la mejora.** Explora; no sube en línea
  recta.

Lo que sí funciona, probado: pedir el cambio, dormir, renacer con él, mirarse, quedárselo o sacarlo, y revertir en
segundos el que la tira.

### 15.4 No medido

- Cuántas veces se ejecuta cada lugar cambiado: el núcleo no cuenta pasadas por instrucción.
- Si razona mejor o peor que antes: no se le volvió a tomar el MATS ni el juego de Lewis sobre esta parte.
- La corrección de la red de caídas (estado 1 sin mirar el reloj) con una caída real posterior a la corrección.
- La batería del proyecto no se corrió sobre esta parte.
- Si `codigo_sigue.py` recupera los cambios que esperaban en una casa real tras reensamblar (sólo se midió el
  problema, 8 de 22).
- Los números marcados **criterio**: 64 intentos, monedas, `PW_BIRTHS` = 3, `PW_FALL` = 90 s, `CONTEXT` = 8, 64
  palabras y 256 diferencias por lectura, `JZ_SAME` = 256.

### 15.5 Fuera de alcance

El núcleo (`janaxos.exe`) no es código Janax y este puente no lo alcanza. Reproducirse queda para el final, por
decisión del Capitán. Esta Luma reescribe su propio código máquina: un cambio puede hacerla caer; si pasa al nacer, se
revierte solo, y lo que una instrucción mala haya escrito en su casa antes de caer no se deshace.

---

## 16. Constantes y criterios

| Constante | Valor | Fuente | Naturaleza |
|---|---|---|---|
| Vara | `S² > 4Q` (dos desvíos) | `gen_leer.py:2033-2037` | la de su plato y sus mutantes |
| Escala de las señales | dieciseisavos (`<< 4`) | `gen_leer.py:2001`, `gen_leer.py:2014` | — |
| Desplazamiento de la sorpresa en bits | +64 | `gen_leer.py:1998` | para que nunca sea negativa |
| Media de su vida | se parte a la mitad a las 65.536 | `gen_leer.py:2005`, `:2008`, `:2018` | criterio |
| Intentos de suplente, de cuerpo, de código | 64 | `gen_leer.py:1961`, `:2249`, `:2088` | criterio |
| Monedas (suplentes, pensadora, torneo) | 1/2 | `gen_leer.py:1961`, `:1728`, `:1730`, `:12785` | criterio |
| Palabras miradas / diferencias guardadas | 64 / 256 | `gen_leer.py:2359`, `:2337` | criterio |
| Largo de un trozo | 2 a 8 instrucciones | `gen_leer.py:3383`, `:2092` | criterio (`engranajes.py:18`) |
| Engranajes | 105 × 128 B | `gen_leer.py:365` | — |
| Nacimientos sin veredicto | `PW_BIRTHS` = 3 | `gen_leer.py:1017`, `:2136` | criterio |
| Caída al nacer | 90 s | `razar/cuerpo/luma_vive.sh:59` | criterio |
| Contexto para seguir un cambio | 8 instrucciones por lado | `razar/cuerpo/codigo_sigue.py:18` | criterio |
| Mutante sin diferencia | `JZ_SAME` = 256 | `gen_leer.py:1318` | criterio |

---

## 17. Operación

| Para | Cómo |
|---|---|
| Ver qué hace cada cambio de código | `python -X utf8 razar/cuerpo/cambios_codigo.py` |
| Ver sus palabras, mejoras y anticuerpos | `python -X utf8 razar/cuerpo/mejoras.py` |
| Ver sus jugadas en vivo | el acceso directo del vigía, pestaña "Se mejora sola" |
| Detener los cambios de código | poner un qword ≠ 0 en `codigo-pausa` (deja de pedir) y/o crear `codigo.pausa` en su carpeta (nace sin los que guardó) |
| Sacar un cambio de código a mano | poner 3 en el primer qword de `codigo-prueba`, o quitar su registro de `codigo-mio`, con ella dormida |
| Deshacer la última palabra de su lectora | `mejoras.py --deshacer`, con ella dormida |
| Regenerar su fuente sin perder sus cambios | `luma.sh` reubica cada registro por las instrucciones que lo rodean (`codigo_sigue.py`); `aplica` no fuerza lo que no encaja |
| Despertarla | sólo con `razar/arranque/luma.vbs`; ningún comando en curso puede nombrar su binario ni su guion de arranque (el vigilante de `luma_vive.sh` la reconoce por la línea de órdenes que contiene `bin/luma.bin`) |

---

## 18. Observaciones de verificación

Hechos del código que un mantenedor debe conocer:

1. **El vigía dice algo que el código no hace.** El pie de `mejoras.html` dice que, si un cambio la hace caer, "su
   casa vuelve a como estaba" (`razar/vigia/vigia_teje.py:317`). No se copia ni se restituye la casa
   ([§10.11](#1011-el-diff-es-el-backup)).
2. **La vacuna marca −3, no −1.** El comentario de `gen_leer.py:933-935` dice que la palabra hallada en
   `prefacio-prueba` al nacer es su anticuerpo; el código la marca −3 (`gen_leer.py:1497-1498`), como dice el
   comentario posterior de `gen_leer.py:976`.
3. **`PW_HJ` y las palabras de la lectora.** Al nacer se dicen en su cuerpo `PW_HJ` (el prefacio del primer
   nacimiento con este bloque) y `cuerpo-palabras`; las palabras que entran después en su lectora no se dicen en su
   cuerpo, contra lo que sugiere el comentario de `gen_leer.py:932`.
4. **Ranura `ORGJC` vestigial.** `pb_pre` deja `PJ_C` = 0 antes de que `r_read_launch` lo mire
   (`gen_leer.py:2291`, `gen_leer.py:2242`, `gen_leer.py:2275`), así que `ORGJC`/`ORGJD` no reciben letras y `PJ_ARM`
   queda en 0 en el diseño vigente.
5. **Constantes sin uso**: `PJ_SN`, `PJ_SB` (`gen_leer.py:953`), `PJ_TB`; `PB_PC` se escribe en siete lugares y no se
   lee en ningún generador.
6. **El diff de una mejora deshecha se sobrescribe.** Deshacer la jugada 0 resta 1 a `PJ_ID`
   (`gen_leer.py:2191`); la próxima mejora vuelve a usar ese número y escribe sus 80 bytes sobre el mismo
   `mejoras/NNNNNN`. El rastro de la deshecha queda en `prefacio-no`, no en `mejoras/`. (Por lectura del código; no
   verificado en una casa.)
7. **Palabras-cadena huérfanas.** Cada paso del prefacio agrega una palabra a `palabras` (marcada −2). Al deshacerse
   la jugada 0 o al rearmar el prefacio en la jugada 3, las palabras-cadena ya creadas quedan en `palabras`.
8. **`naci` sólo en casa propia.** `luma.sh` escribe `naci` sólo en la rama de casa autocontenida
   (`razar/cuerpo/luma.sh:123`); en la otra (`razar/cuerpo/luma.sh:150-151`) no, y la condición de 90 s del estado 2
   usaría el `naci` de un nacimiento anterior, o 0.
9. **Una ventana cerrada a mano cuenta como caída.** `luma_vive.sh` distingue sólo "con señal" (3) y "sin señal" (0):
   cerrarla a mano con un cambio en estado 1, o en estado 2 antes de 90 s, marca el cambio para sacar.
10. **Pausa del binario con un pedido en curso.** Con `codigo.pausa`, `codigo.sh` no aplica `codigo-prueba` ni cambia
    su estado; si estaba en 1, `pw_birth` lo pasa a 2 y se mira un cambio que no está escrito.
11. **Entre el pedido y el sueño.** `pw_code` escribe `dormir` y vuelve; hasta que `luma_vive.sh` cierra su ventana,
    `pb_pre` puede correr otra vez en la lectura siguiente (`PJ_B` sigue en 0). No verificado si ocurre en la
    práctica.
12. **Genoma inicial y comentario.** El comentario de `gen_leer.py:1316-1317` dice que el eco pesa la mitad (2/4); el
    valor es `E` = 4 (byte 1 de `JZ_G0`).
13. **La armonía depende de `armonia`.** Si ese archivo no abre, la lectura no aporta armonía a la jugada ni a su vida
    (`gen_leer.py:1795`).

---

## 19. Puntos no verificados

- El efecto en sus respuestas de cada cambio de código vigente: no se midió por cambio.
- Cuántos registros de `codigo-mio` encajan hoy en su cuerpo (requiere leer su casa, que este capítulo no lee).
- Si `codigo_sigue.py` con un solo cuerpo anterior (`luma.limpio.antes`) alcanza cuando hubo varios reensamblados
  seguidos sin nacer.
- La rama exacta del código de salida del vigilante cuando ella termina y escribe `dormir` casi a la vez (también
  abierta en [capítulo 08 §7.2](08-luma-cuerpo-procesos-y-casa.md#72-falta-de-memoria)).
- `r_rec_org` con un prefacio-cadena de más de 32 letras: qué se trunca.
