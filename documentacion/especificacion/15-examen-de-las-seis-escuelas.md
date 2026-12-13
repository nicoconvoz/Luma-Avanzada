# 15. El examen de las seis escuelas: memoria, primera pasada, racha sin cortes, formas aplicadas a su cubo y señas propias

Este capítulo especifica el examen que Luma rindió el 2026-12-11 (versión v8.61): aprender 54 señas de 8 × 8 con su
escuela de lado 100 (un millón de piezas) y acertar después 216 seguidas en seis formas de **su cubo**. Cubre el
archivo [`juego`](#3-el-archivo-juego-24-palabras) en sus 24 palabras, el estado de la partida en la sala del juez,
las filas y la tabla de lo oído, la [prueba 4](#6-prueba-4-señas-que-se-ven) (señas) y la [prueba 3](#7-prueba-3-lo-nunca-visto)
(lo nunca visto), el ciclo de una ronda, los tres mecanismos del Capitán que la hicieron llegar
([primera pasada y racha](#9-primera-pasada-y-racha-sin-cortes), [reparar primero](#10-lo-que-rompe-la-racha-se-resuelve-primero)
y [memoria de la partida](#11-una-partida-cortada-sigue-desde-donde-quedó)), las [escuelas sucesivas](#12-las-escuelas-fases-2-3-y-4),
las [formas aplicadas al cubo](#13-las-formas-aplicadas-a-su-cubo-orden-11) con su archivo `estructuras` y la orden 11
de la escuela, el [cubo de lado 100](#14-un-cubo-de-lado-100-que-entra-en-memoria), la [página del vigía](#15-la-página-del-juego-en-el-vigía),
[lo medido](#16-lo-medido-2026-12-11), las [diferencias entre la v8.61 y el código actual](#17-diferencias-entre-la-v861-y-el-código-actual)
y [lo que no está probado](#20-lo-que-no-está-probado). No cubre: la regla básica del juego de Lewis, la escuela que
alimenta sólo el frente de la melodía, las muñecas rusas ni las notas con su largo
([capítulo 14](14-juego-escuela-y-notas.md)); el protocolo completo de `cardumen_cubo.jsm`
([capítulo 07, §4.2](07-razar-cardumen-canto-hilos.md#42-cardumen_cubojsm-protocolo)); el formato general de la casa
([capítulo 08](08-luma-cuerpo-procesos-y-casa.md#08-luma-cuerpo-generadores-procesos-y-formato-de-su-casa)); la semántica
de cada pedido al núcleo ([capítulo 04](04-nucleo-abi-de-pedidos.md#8-tabla-resumen-de-pedidos)); sus cambios de su
propio código ([capítulo 13](13-automejora.md)). La prueba 5 (preguntas) y la escuela que contesta en la charla,
agregadas el 2026-12-12 sobre el mismo bloque, no se especifican aquí salvo donde comparten campos o rutas con el
examen ([§17](#17-diferencias-entre-la-v861-y-el-código-actual)).

Fuentes de este capítulo: el código actual (2026-12-13), los cambios completos de la v8.61
([`avanzada-v8.61.diff`](../razar/datos/avanzada-v8.61.diff)), la medición
([`examen-seis-escuelas-2026-12-11.md`](../razar/datos/examen-seis-escuelas-2026-12-11.md)), las notas de la versión
([`release-avanzada-v8.61.md`](../release-avanzada-v8.61.md)) y [nuestras señas](../razar/senas-propias.md).

---

## 1. Convenciones

### 1.1 Fuentes y citas

- `gen_leer.py:N` abrevia `razar/cuerpo/gen_leer.py:N`; `cardumen_cubo.jsm:N` abrevia
  `razar/cardumen/cardumen_cubo.jsm:N`. Toda otra ruta se da completa, relativa a la raíz del proyecto.
- Las líneas son las del código al 2026-12-13, no las de la v8.61. Donde el código actual difiere de lo que corrió
  en el examen, se dice en el lugar y se resume en [§17](#17-diferencias-entre-la-v861-y-el-código-actual).
- `gen_leer.py` es un generador: `o("etiqueta:")` emite una etiqueta y `J("...")` instrucciones del idioma Janax. Lo
  especificado es el código emitido, no los comentarios. Las reglas de lectura del generador son las del
  [capítulo 09, §1.1](09-luma-conversacion-y-respuesta.md#11-fuentes-y-citas).
- Los desplazamientos de este capítulo se obtuvieron evaluando la cabecera del generador
  (`gen_leer.py:1-1360`) sin ejecutar `make()`.
- **Criterio** marca un número que no salió de una medición; **medido** lleva fecha y condiciones; **derivado del
  código** es una consecuencia leída en el código y no observada en ejecución.

### 1.2 La sala del juez y sus accesos

Todo el estado del juego vive en la **sala del juez**: una sala de `JZ_ROOM = 0x2020` bytes (`gen_leer.py:881`) que
`jz_room` pide la primera vez que hace falta, pone a cero y deja apuntada desde el qword `B + JZP`, con
`JZP = 0x1720` (`gen_leer.py:874`, `gen_leer.py:1465-1469`). Al pedirla se escriben en ella las etiquetas `juego`,
`juego-rondas`, `codigo-pausa`, `estructuras` y `juego-memoria` (`gen_leer.py:1470-1473`); la de `senas` la escribe
`gj_rooms` en el modo 4 (`gen_leer.py:10024`).

| Elemento | Significado | Fuente |
|---|---|---|
| `jl(r, OFF)` / `js(r, OFF)` | Lee/escribe el qword `[B + JZP] + OFF` (usa `j6`). | `gen_leer.py:1371-1372` |
| `gj_at(reg, base, idx)` | `reg` = dirección del qword `idx` de la fila cuya dirección está en `base`: `[base] + 8·idx`. | `gen_leer.py:9917-9918` |
| `dl` / `ds` | Lectura/escritura en la sala de la palabra `DLR` ([capítulo 09, §2.1](09-luma-conversacion-y-respuesta.md#21-la-sala-de-la-palabra-dlr-32768-bytes)); aquí, los campos `MU_*` de la música (`MU_TSV` y vecinos, `gen_leer.py:1300`). | `gen_leer.py:4221-4222` |
| `r_open`, `r_file`, `r_tocar`, `r_alloc` | Como en el [capítulo 09, §1.2](09-luma-conversacion-y-respuesta.md#12-registros-y-accesos). `r_file` con `j10` = 5 leer, 6 escribir, 7 cerrar, 38 posicionar. | — |
| `r_mus_say(j1)` | Dice una palabra a su escuela con el pedido 30. | `gen_leer.py:9690-9691` |
| `r_randmod(n)` | Azar en `[0, n)` ([capítulo 09, §1.4](09-luma-conversacion-y-respuesta.md#14-deseo-y-azar)). | — |

### 1.3 Archivos de la casa

- El nombre de un archivo en el anfitrión es su etiqueta en hexadecimal
  ([capítulo 08, §1.3](08-luma-cuerpo-procesos-y-casa.md#13-etiquetas-y-nombres-de-archivo)). Los del examen:

| Etiqueta | Bytes | Nombre en el anfitrión |
|---|---|---|
| `juego` | 5 | `6a7565676f` |
| `juego-rondas` | 12 | `6a7565676f2d726f6e646173` |
| `juego-memoria` | 13 | `6a7565676f2d6d656d6f726961` |
| `senas` | 5 | `73656e6173` |
| `estructuras` | 11 | `6573747275637475726173` |
| `codigo-pausa` | 12 | `636f6469676f2d7061757361` |

- El [pedido 4](04-nucleo-abi-de-pedidos.md#93-archivos-del-sistema) abre con `OPEN_ALWAYS`: abrir un archivo que no
  existe lo **crea vacío**. El pedido 6 escribe desde la posición actual y **no trunca**: un archivo reescrito desde
  0 con menos bytes conserva su cola anterior. Las dos cosas importan para `juego-memoria`
  ([§11.1](#111-formato-de-juego-memoria)).
- Todos los enteros de los archivos son qwords de 64 bits en orden little-endian, salvo donde se dice otra cosa.

---

## 2. Qué es el examen

### 2.1 El encargo

Luma aprende 54 señas con su escuela de lado 100, en orden al azar, hasta acertar 216 seguidas (cada seña cuatro
veces). Después rinde el mismo examen en seis formas de su cubo: el suyo nacido de otra semilla, y su cubo
recableado disperso, jerárquico, circular, modular y caótico. El examen lo especificó el Capitán: **siempre su cubo,
y ella jugando como juega** (*«sin cubo no hay Luma»*). En las seis acertó **216 de 216 seguidas**
([§16](#16-lo-medido-2026-12-11)).

### 2.2 La partida medida

El archivo `juego` con que se rindió (de [`examen-seis-escuelas-2026-12-11.md`](../razar/datos/examen-seis-escuelas-2026-12-11.md)):

| Palabra | Campo | Valor |
|---|---|---|
| 0 | modo | 4 (señas) |
| 1 | K | 54 |
| 11 | techo de rondas | 10⁹ |
| 12 | lado | 100 |
| 13 | lado abierto | 0 (entera) |
| 14 | cosa por su suerte | distinto de 0 (al azar) |
| 15 | escuelas después de llegar | 6 |
| 16 | techo de rondas por escuela | 20.000 (criterio) |
| resto | — | 0 |

Una vida, con sus cambios de código en pausa ([§18](#18-operación)) y su cuerpo idéntico al armado limpio.

### 2.3 Mapa de los mecanismos

| Qué | Dónde |
|---|---|
| El archivo `juego` y el estado de la partida | `GJ`, `G3`, `G4`, `G5` (`gen_leer.py:1052-1172`); `gj_init` (`gen_leer.py:9928-9964`); `gj_save` (`gen_leer.py:10985-10990`) |
| Las señas: huella de 64 bits | `gen_leer.py:10021-10038` |
| Lo nunca visto (prueba 3) | `g3_go`, `g3_round` (`gen_leer.py:10932-11043`) |
| La ronda | `gj_frame` (`gen_leer.py:10163-10266`), `gj_sing` (`gen_leer.py:10268-10293`), `gj_round` (`gen_leer.py:10806-10930`) |
| Primero recorre todo, después la racha sin cortes | `GJ_PASS` (`gen_leer.py:1172`), `gjf_pl` (`gen_leer.py:10218-10232`), `gj_inpass` (`gen_leer.py:10100-10104`) |
| Lo que rompe la racha se resuelve primero | `GJ_FIX` (`gen_leer.py:1162`), `gjf_pk` (`gen_leer.py:10216-10217`) |
| Una partida cortada sigue desde donde quedó | `G5_RES` (`gen_leer.py:1155`), `gj_mem` (`gen_leer.py:10106-10116`), lectura en `gen_leer.py:10045-10086` |
| En cada escuela juega como juega | `gj_lrn` (`gen_leer.py:10096-10099`), `gjr_free` (`gen_leer.py:10866-10875`) |
| Las escuelas sucesivas | `gjf_t1`, `gjf_p3`, `gjf_sh` (`gen_leer.py:10174-10207`) |
| Las formas aplicadas a su cubo | `razar/cuerpo/estructuras.py`; orden 11 (`cardumen_cubo.jsm:74-77`, `cardumen_cubo.jsm:175-236`) |
| Un cubo de lado 100 | `WCAP` (`cardumen_cubo.jsm:78-84`), `born` (`cardumen_cubo.jsm:335-629`), `mu_gx` (`gen_leer.py:9849-9852`) |
| La página del vigía | `pagina_juego` (`razar/vigia/vigia_teje.py:360-466`) |
| Nuestras señas | `razar/cuerpo/senas_huellas.py`, [`huellas-de-las-senas.txt`](../razar/datos/huellas-de-las-senas.txt) |

---

## 3. El archivo `juego` (24 palabras)

### 3.1 Formato

192 bytes: 24 qwords. Las palabras 0..13 se copian a `GJ` y las 14..23 a `G3` de la sala del juez
(`gen_leer.py:9931`, `GJ_SAVE = 112`, `gen_leer.py:1289`). El significado de 14..16 depende del modo.

| Byte | Palabra | Nombre | En la sala del juez | Contenido |
|---|---|---|---|---|
| 0 | 0 | `GJ_ON` | 0x18A0 | Modo: 0 ninguno; 1 cosas sin nombre; 2 sus ocho formas; 3 lo nunca visto; 4 señas; 5 preguntas (2026-12-12). Lo pone a 0 la partida al terminar. |
| 8 | 1 | `GJ_K` | 0x18A8 | K, cuántas cosas (1..255; con 0 o ≥ 256 no hay partida, `gen_leer.py:9932`). |
| 16 | 2 | `GJ_R` | 0x18B0 | Rondas jugadas. |
| 24 | 3 | `GJ_ST` | 0x18B8 | Estado de la ronda: 0 nada pendiente; 1 cantó la cosa y espera su melodía; 2 la cantó otra vez (se oye sin leer). |
| 32 | 4 | `GJ_M` | 0x18C0 | La cosa en curso. |
| 40 | 5 | `GJ_HITS` | 0x18C8 | Aciertos en su cubo (no se cuentan en las escuelas con techo, [§12.4](#124-fase-4-con-techo-juega-como-juega-gjr_free)). |
| 48 | 6 | `GJ_STREAK` | 0x18D0 | Aciertos seguidos de la racha. |
| 56 | 7 | `GJ_ARR` | 0x18D8 | Ronda en que llegó (0: todavía no). |
| 64 | 8 | `GJ_MSG` | 0x18E0 | Canciones enviadas. |
| 72 | 9 | `GJ_BEST` | 0x18E8 | Su última respuesta. |
| 80 | 10 | `GJ_DONE` | 0x18F0 | Hecho. |
| 88 | 11 | `GJ_CEIL` | 0x18F8 | Techo de rondas. |
| 96 | 12 | `GJ_N` | 0x1900 | Lado de su escuela para esta vida (0: `MU_N = 5`). |
| 104 | 13 | `GJ_OPEN` | 0x1908 | Lado abierto (0: entera). |
| 112 | 14 | `G3_A` | 0x19F8 | Modos 1, 2, 4: distinto de 0, la cosa de cada ronda la elige su suerte y no el turno. Modo 3: A, valores del primer rasgo. |
| 120 | 15 | `G3_B` | 0x1A00 | Modos 1, 2, 4: cuántas escuelas después de llegar. Modo 3: B. |
| 128 | 16 | `G3_H` | 0x1A08 | Modos 1, 2, 4: techo de rondas por escuela si se la deja aprender (0: sólo preguntada). Modo 3: H. |
| 136 | 17 | `G3_PH` | 0x1A10 | Fase. Modos 1, 2, 4: 0 su cubo; 2 pide escuela nueva; 3 la escuela nace o se cablea; 4 se juega en ella. Modo 3: 0 práctica; 1 preguntada. |
| 144 | 18 | `G3_TR` | 0x1A18 | Rondas preguntadas (en fase 4: rondas en esta escuela). |
| 152 | 19 | `G3_TH` | 0x1A20 | De ellas, acertadas. |
| 160 | 20 | `G3_TA` | 0x1A28 | Modo 3: acertadas en el rasgo a. (Modo 5: dónde empiezan las cosas nuevas.) |
| 168 | 21 | `G3_TB` | 0x1A30 | Modo 3: acertadas en el rasgo b. |
| 176 | 22 | `G3_KT` | 0x1A38 | Modo 3: cosas que practica. (Modo 5: preguntas nunca practicadas.) |
| 184 | 23 | `G3_KH` | 0x1A40 | Modo 3: cosas escondidas. |

### 3.2 Primera lectura: el lado de la escuela (`r_mus_init`)

Antes de que exista la sala del juez, `r_mus_init` (`gen_leer.py:9654-9689`) pide una sala de 256 bytes (`MU_TSV`,
dirección en `DLR + 0x7B68`, `gen_leer.py:1300`), la pone a cero, escribe en ella las etiquetas `juego` (+112),
`escuela` (+192) y `caminos` (+232) (`gen_leer.py:9666-9668`) y lee en +0 los primeros 112 bytes de `juego`
(`gen_leer.py:9669-9670`). Campos de esa sala que usa el juego (`gen_leer.py:530-533`, `gen_leer.py:542`):

| Desplazamiento | Contenido |
|---|---|
| 0..111 | Las palabras 0..13 de `juego`, tal como se leyeron. |
| 104 | Sobrescrito con `1 << 40`: cuántas notas puede tener una melodía (sin tope práctico) (`gen_leer.py:9679`). Pisa la copia de la palabra 13. |
| 120 (`ME_GAME`) | 1 si esta vida es de una partida. |
| 128 (`ME_OPEN`) | Lado abierto con que nace la escuela. Antes del algoritmo se cargan aquí los 56 bytes del archivo `escuela` (su estado de todos los días: lado abierto, S, Q y lo pagado y juzgado; `gen_leer.py:9672-9673`). |

Algoritmo (`gen_leer.py:9675-9687`):

1. Si `juego[0] ≠ 0` y `juego[10] = 0`, la vida es de una partida: `ME_GAME = 1` y el lado es `juego[12]`, o
   `MU_N = 5` si es 0. Si no, el lado es `MU_MAX` (100 en el código actual, [§17](#17-diferencias-entre-la-v861-y-el-código-actual)).
2. `MU_SIDE` = el lado; `MU_N2V` = lado².
3. `ME_OPEN`: en una partida, el lado entero; fuera de una partida, el que trajo `escuela`. Si queda 0, `MU_N = 5`;
   nunca mayor que el lado.
4. Orden 5 a la escuela: `((RNG & 0xFFFF) << 24) | (lado << 16) | 5`, con `mu_gx` sumando olas y pasos en una
   partida ([§14.1](#141-la-orden-5)). `MU_ST = 1`.

### 3.3 Segunda lectura: la partida (`gj_init`)

`gj_init` corre una vez por vida (`GJ_INIT`, 0x1910) y sólo en su cuerpo (`PENS = 0`). Lo llaman `gj_frame` cuando
la escuela ya existe (`gen_leer.py:10164`) y el lugar de sus jugadas sobre sí misma (`gen_leer.py:2224`): mientras
`GJ_ON ≠ 0`, esas jugadas esperan. Algoritmo (`gen_leer.py:9928-9964`):

1. Abre `juego` (5 bytes de etiqueta). Si falla, `GJ_ON = 0` (`gji_off`).
2. Lee 112 bytes en `GJ` y 80 en `G3`; cierra.
3. Sin partida (`gji_off`) si `GJ_DONE ≠ 0`, `GJ_ON = 0`, `GJ_K = 0` o `GJ_K ≥ 256`.
4. `G5_RES = 0`, `GJ_FIX = 0`. Si `GJ_R = 0` o el modo es 3: partida nueva (`gji_new`). Si no, es una partida
   cortada:
   - `G5_RES = 1`; se ponen a 0 `GJ_ST`, `GJ_M`, `GJ_BEST`, `G3_TR`, `G5_NI`, `G5_BUF`.
   - Si `G3_PH ≠ 0`: `G3_PH = 2` (la escuela en que estaba se empieza de nuevo; en el modo 5, `G3_PH = 4`),
     `G3_TH = 0`, `G6_PZ = 0` (`gen_leer.py:9938-9940`).
5. Partida nueva (`gji_new`, `gen_leer.py:9941-9943`): a 0 `GJ_R`, `GJ_ST`, `GJ_M`, `GJ_HITS`, `GJ_STREAK`,
   `GJ_ARR`, `GJ_MSG`, `GJ_BEST`, `G3_PH`, `G3_TR`, `G3_TH`, `G5_SI`, `G5_NI`, `G5_OFF`, `G5_BUF`, `GJ_PASS`,
   `GJ_PST`, `GJ_POF`, `G6_PZ`.
6. Modo 3 ([§7.1](#71-campos-y-cosas-escondidas)): con `G3_B = 0` no hay partida (`gji_off`); si no, cuenta `G3_KT` y
   `G3_KH`, y sin cosas que practicar (`G3_KT = 0`) tampoco hay partida.

Las filas, la tabla y la memoria se arman después, en el primer cuadro en que la escuela está quieta (`gj_rooms`,
[§5](#5-las-filas-y-la-tabla-de-lo-oído)).

### 3.4 Escritura (`gj_save`)

Al final de cada ronda (`gen_leer.py:10927`, `gen_leer.py:11041`) `gj_save` abre `juego`, se posiciona en 0 y
escribe 112 bytes desde `GJ` y 80 desde `G3` (`gen_leer.py:10985-10990`). Al terminar la partida (`GJ_DONE ≠ 0`),
`GJ_ON = 0` en memoria (`gen_leer.py:10928`) **después** de guardar: el archivo conserva el modo y `GJ_DONE = 1`, lo
que basta para que la próxima vida no juegue ([§3.2](#32-primera-lectura-el-lado-de-la-escuela-r_mus_init), paso 1).

---

## 4. El estado de la partida en la sala del juez

Además de las 24 palabras de [§3.1](#31-formato), el juego usa (`gen_leer.py:1053-1057`, `gen_leer.py:1092-1101`,
`gen_leer.py:1144-1172`, `gen_leer.py:1210-1223`):

| Desplazamiento | Nombre | Contenido |
|---|---|---|
| 0x1910 | `GJ_INIT` | 1 si `gj_init` ya corrió en esta vida. |
| 0x1918 | `GJ_READ` | Dirección de la tabla de lo oído ([§5.2](#52-la-tabla-de-lo-oído-gj_read)). |
| 0x1920 / 0x1928 | `GJ_FEAT` / `GJ_NF` | Lista de las notas de la melodía en curso y cuántas son. |
| 0x1930..0x1950 | `GJ_T1`..`GJ_T5` | Rasguños. |
| 0x1958 / 0x1960 | `GJ_LB` / `GJ_LB2` | Etiquetas `juego` y `juego-rondas`. |
| 0x1970 | `GJ_SAY` | Dirección de la fila "pieza dicha" (K qwords). |
| 0x1978 | `GJ_WORD` | Dirección de la fila "con qué se nombra". |
| 0x1980 | `GJ_HEARD` | Dirección de la fila "notas oídas en total". |
| 0x1988 / 0x1990 / 0x1998 | `GJ_HCAP` / `GJ_HBITS` / `GJ_HUSED` | Lugares de la tabla, log₂ de los lugares, lugares usados. Contiguos: se guardan como un bloque de 24 bytes. |
| 0x19A0 | `GJ_FCAP` | Capacidad de `GJ_FEAT` (qwords). |
| 0x19A8..0x19C0 | `GJ_T6`..`GJ_T9` | Rasguños de la adivinanza. |
| 0x19C8..0x19E0 | `GJ_G1`..`GJ_G4` | Rasguños de crecer la tabla. |
| 0x19F0 | `GJ_MISS` | Dirección de la fila "errores de cada cosa". |
| 0x1A48..0x1A90 | `G3_THING`, `G3_GA`, `G3_GB`, `G3_LO`, `G3_HI`, `G3_I`, `G3_WA`, `G3_WB`, `G3_OKA`, `G3_OKB` | Prueba 3 ([§7](#7-prueba-3-lo-nunca-visto)). |
| 0x1A98 | `G4_ROW` | Dirección de la fila de huellas de las señas (K qwords). |
| 0x1AA0 / 0x1AA8 / 0x1AB0 | `G4_BUF` / `G4_LB` / `G4_I` | Sala de lectura de una seña; etiqueta `senas`; índice. |
| 0x1AB8 / 0x1AC8 | `PW_PZL` / `PW_PZ` | Etiqueta `codigo-pausa`; su primera palabra ([§18](#18-operación)). |
| 0x1AE0 | `G5_SI` | Escuela en que está: 0 su cubo de otra semilla; 1..5 las formas. |
| 0x1AE8 | `G5_NI` | Órganos de entrada de la forma (0: su cubo recableado, sin adaptador). |
| 0x1AF0 | `G5_BUF` | Sala con la forma leída (0: ninguna). |
| 0x1AF8 | `G5_C` | Piezas (u órganos) de la forma. |
| 0x1B00 | `G5_OFF` | Posición de la próxima forma en `estructuras` (0: todavía ninguna; la primera está en 8). |
| 0x1B08 | `G5_SH` | Corrimiento de su suerte para preguntar sin dejarla aprender. |
| 0x1B10 | `G5_LB` | Etiqueta `estructuras`. |
| 0x1B20 / 0x1B28 | `G5_T` / `G5_HS` | Palabra de la forma por enviar; cupo de este cuadro (256). `G5_HS` también guarda la huella de 20 bits de la melodía al registrar una ronda. |
| 0x1B30 | `G5_RES` | 1 si esta vida sigue una partida cortada. |
| 0x1B38 | `G5_OFF0` | Dónde empieza en `estructuras` la forma de la escuela en curso (lo que se guarda). |
| 0x1B40 | `G5_MLB` | Etiqueta `juego-memoria`. |
| 0x1B50 | `GJ_FIX` | La cosa que se está reparando + 1 (0: ninguna). |
| 0x1B58 / 0x1B60 / 0x1B68 | `GJ_PASS` / `GJ_PST` / `GJ_POF` | Primera pasada: hasta dónde (0..4K), paso, comienzo. Contiguos: se guardan como un bloque de 24 bytes. |
| 0x1C88 | `GJ_LMISS` | Errores en la vuelta en curso de la primera pasada (2026-12-12). |
| 0x1C90 / 0x1C98 | `GJ_RST` / `GJ_ROF` | Paso y comienzo de la racha por vueltas (sólo modo 5). |
| 0x1CA0 | `GJ_KN` | Cuántas cosas recorre la primera pasada (K salvo en el modo 5). |

El bloque `GJ` mide `GJ_SIZE = 576` bytes (`gen_leer.py:1289`): de 0x18A0 a 0x1AE0, donde empieza `G5`.

---

## 5. Las filas y la tabla de lo oído

### 5.1 Las cuatro filas

`gj_rooms` (`gen_leer.py:9965-9970`) pide cuatro salas de `8K + 64` bytes y pone a cero sus K qwords:

| Fila | Qword de la cosa m |
|---|---|
| `GJ_SAY` | La palabra que se le canta a la escuela: tres piezas del piso, 16 bits cada una (bits 0..15, 16..31, 32..47). |
| `GJ_WORD` | Con qué se nombra. Modos 1 y 3: el número de una palabra de `palabras` ([§6.3](#63-el-nombre-de-una-seña-gj_name)). Modos 2, 4 y 5: 1 + cuántas veces se renombró. 0: todavía sin nombre. |
| `GJ_HEARD` | Cuántas notas oyó, en total, de las melodías de m. |
| `GJ_MISS` | Cuántas veces falló m (desde la última muñeca abierta). |

### 5.2 La tabla de lo oído (`GJ_READ`)

Una tabla de dispersión con direccionamiento abierto (`gen_leer.py:10040-10043`, `gen_leer.py:10118-10143`):

- **Entrada**: 16 bytes, `{clave, veces}`. Clave 0: vacía.
- **Clave** de la cosa m y la nota t: `(t | m << 40) + 1` (`gen_leer.py:10815`, `gen_leer.py:10830`). Una nota es
  el índice de un bit de la melodía: paso · lado² + pieza de la cara de arriba ([capítulo 14](14-juego-escuela-y-notas.md)).
- **Lugar inicial**: `(clave · GOLD) >> (64 − GJ_HBITS)`, con `GOLD = 0x9E3779B97F4A7C15` (`gen_leer.py:335`);
  sondeo lineal `+1` con máscara `GJ_HCAP − 1` (`gj_find`, `gen_leer.py:10118-10124`).
- **Nace** con `GJ_HCAP = 1024`, `GJ_HBITS = 10`, `GJ_HUSED = 0`: una sala de `16·1024 + 64` bytes en cero.
- **`gj_inc`** (`gen_leer.py:10125-10131`): si la clave existe, `veces + 1`; si no, la escribe con `veces = 1`,
  `GJ_HUSED + 1`, y si `2·GJ_HUSED ≥ GJ_HCAP` llama a `gj_grow`.
- **`gj_grow`** (`gen_leer.py:10132-10143`): duplica `GJ_HCAP`, suma 1 a `GJ_HBITS`, pide una sala nueva en cero,
  reinserta cada entrada no vacía con `gj_find` y devuelve la vieja (pedido 3).

### 5.3 La lista de notas de una melodía (`GJ_FEAT`)

Nace con 1024 qwords (`GJ_FCAP = 1024`, `gen_leer.py:10040`; la sala de `8·1024 + 64` bytes, `gen_leer.py:10044`). `gj_notes` (`gen_leer.py:10787-10805`) recorre la melodía
(`MU_BUF`) de a palabras de 64 bits; una palabra en 0 se salta; antes de leer una palabra no vacía, si
`GJ_NF + 64 ≥ GJ_FCAP`, `gj_fgrow` duplica la lista (`gen_leer.py:10144-10150`). Cada bit encendido de índice
menor que `MU_STEPS · MU_N2V` (acotado por el qword +104 de `MU_TSV`) agrega su índice a la lista.

---

## 6. Prueba 4: señas que se ven

### 6.1 El archivo `senas`

K señas, 64 bytes cada una, una detrás de otra: el brillo de la seña en 8 × 8, fila por fila (byte
`k = 8·fila + columna`, 0 = negro). No tiene cabecera.

| Byte | Contenido |
|---|---|
| `64·i + k` | Brillo del cuadrito k de la seña i (0..255). |

Dos armadores, fuera de ella:

- `razar/cuerpo/senas.py <lámina.png> <columnas> <filas> [casa]`: corta una lámina en sus celdas, toma de cada una
  los cuatro quintos interiores (deja afuera una décima por lado), la reduce a 8 × 8 con interpolación bilineal en
  escala de grises y escribe los bytes. Informa cuántas huellas distintas dan
  (`razar/cuerpo/senas.py:7-17`).
- `razar/cuerpo/senas_huellas.py [huellas.txt] [casa]`: arma `senas` desde las huellas, **sin la lámina**: cada bit
  1 da 255 y cada bit 0 da 0. Rechaza una huella toda luz o toda sombra (no tiene media sobre la que pararse)
  (`razar/cuerpo/senas_huellas.py:9-13`). Con la regla de [§6.2](#62-la-huella-de-una-seña), una luz vale
  `255·64` y la suma es a lo sumo `255·63`, así que devuelve la misma huella bit por bit: verificado con las 54.

### 6.2 La huella de una seña

`gj_rooms`, en el modo 4 (`gen_leer.py:10021-10038`): pide `G4_ROW` (`8K + 64` bytes) y `G4_BUF` (128 bytes), abre
`senas` y, para cada seña i < K:

1. Pone a 0 el primer qword de `G4_BUF` y lee 64 bytes.
2. `S` = suma de los 64 brillos.
3. Bit k de la huella = 1 si `64·v_k − S > 0`, es decir, si el cuadrito es **estrictamente** más claro que el brillo
   medio de esa misma seña. Es un umbral propio de cada seña: ningún número de este archivo.
4. `G4_ROW[i]` = la huella.

Si `senas` no abre, el modo 4 sigue sin huellas: `G4_ROW` ya se pidió y el pedido 2 da la sala en ceros
([capítulo 04, §9.2](04-nucleo-abi-de-pedidos.md#92-memoria-y-cajas)), así que todas valen 0. Lo que Luma mira de una
seña es sólo esta huella: 64 bits. La palabra que canta sale de esa huella ([§6.3](#63-el-nombre-de-una-seña-gj_name)):
no hay nombre sin ver.

### 6.3 El nombre de una seña (`gj_name`)

`gj_name` (`gen_leer.py:10742-10785`) nombra la cosa `GJ_M`. Los modos pares (2, 4) y el 5 nombran **por lo que la
cosa es**; los impares (1, 3), con una palabra suya ([capítulo 14](14-juego-escuela-y-notas.md)).

Modo 4:

1. `p` = `G4_ROW[m]` (`gjn_b4`, `gen_leer.py:10764-10765`).
2. `w` = `GJ_WORD[m]` (veces que ya se nombró). Si `w ≠ 0`, `p` se rota a la derecha `8·w mod 64` bits
   (`gjn_bp`, `gen_leer.py:10768-10770`). `GJ_WORD[m] = w + 1`.
3. **Primer nombre** (`w = 0`): `GJ_SAY[m]` = las tres piezas de `p` (`gj_piezas`).
4. **Renombrar** (`gjn_one`, `gen_leer.py:10778-10785`): cambia **una** de las tres piezas por la pieza de los 16
   bits bajos de `p`. Cuál: en los modos pares, `w mod 3` (cada una a su turno); en los impares, una por su suerte.

**`gj_piezas`** (`gen_leer.py:10735-10740`): de un número de 64 bits salen tres piezas del piso de la muñeca
abierta. Para k = 0, 1, 2: `v = (p >> 16k) & 0xFFFF`; `v' = v mod OPEN²`; `x = v' mod OPEN`; `y = v' div OPEN`;
pieza = `x + y · MU_SIDE` (capa z = 0). Una seña se dice en el mismo lugar cuando se abre una muñeca más.

### 6.4 Nuestras señas

Las señas de la lámina son de su autora y no se publican. Lo que Luma mira de ellas, la huella de 64 bits, se
publica como **nuestro sistema de señas**: [`senas-propias.md`](../razar/senas-propias.md) y
[`huellas-de-las-senas.txt`](../razar/datos/huellas-de-las-senas.txt).

Formato de `huellas-de-las-senas.txt`: líneas que empiezan con `#` son comentario; cada otra línea no vacía es una
huella en hexadecimal (16 dígitos). Bit k = cuadrito `k = 8·fila + columna`, el de menor peso arriba a la
izquierda. Orden: el de la hoja, de izquierda a derecha y de arriba abajo, nueve por fila.

Propiedades, calculadas sobre el archivo el 2026-12-13:

| Propiedad | Valor |
|---|---|
| Huellas | 54, todas distintas |
| Luces por huella | de 18 a 44 |
| Distancia de Hamming entre pares (1.431 pares) | mínima 1, mediana 31, máxima 61 |
| Pares a distancia ≥ 31 | 744 (52 %) |
| Los pares más cercanos (numeradas desde 1, en el orden del archivo) | 24 y 26 (1 cuadrito); 20 y 49 (3); 2 y 10, 7 y 24, 8 y 19, 20 y 25 (4) |

**La 24 y la 26 difieren en un solo cuadrito de 64**, y Luma las distinguió en las seis escuelas
([§16.3](#163-lo-que-se-aprendió-de-paso)). Las huellas las calculó Luma a partir de los símbolos de Sabine Sangitar
(Kryonschule), tal como los muestra la página de la Kryonschule Köln; los símbolos no se incluyen.

---

## 7. Prueba 3: lo nunca visto

### 7.1 Campos y cosas escondidas

Cada cosa es un par de rasgos: `a` de A valores y `b` de B (`K = A·B`; la cosa m es `a = m div B`, `b = m mod B`).
Con `G3_A = A`, `G3_B = B`, `G3_H = H` (`gen_leer.py:1077-1094`):

- Una cosa está **escondida** si `H ≠ 0` y `(a + b) mod H = 0` (`g3_held`, `gen_leer.py:10933-10936`).
- `gj_init` cuenta `G3_KT` (practicadas) y `G3_KH` (escondidas) y pone a 0 `G3_PH`, `G3_TR`, `G3_TH`, `G3_TA`,
  `G3_TB`, `G3_I` (`gen_leer.py:9945-9958`).
- Palabras: una por valor de cada rasgo. Las de a son las cosas 0..A−1 de las filas; las de b, A..A+B−1. Se nombran
  como en el modo 1 (una palabra suya).

### 7.2 Una ronda de la prueba 3

1. **La cosa** (`g3_go`, `gen_leer.py:10937-10945`): avanza `G3_I` en orden (módulo K) hasta una cosa cuya condición
   de escondida es igual a `G3_PH` (fase 0: practicadas; fase 1: escondidas). `G3_WA = a`, `G3_WB = A + b`; nombra las
   que no tengan nombre.
2. **Canto** (`g3_sing`, `gen_leer.py:10947-10956`): orden 6 con dos saludos (`(2 << 8) | 6`), las piezas de `WA` y
   de `WB`, una por paso. En la fase 1 lleva el bit 16: la escuela sólo oye.
3. **Lectura** (`g3_round`, `gen_leer.py:10992-11002`): `GA` = la palabra de [0, A) y `GB` = la de [A, A+B) cuyas
   melodías tuvieron más de estas notas como parte de todo lo oído con ella (`g3_arg`, la misma regla de
   [§8.4](#84-la-adivinanza)). Un rasgo está bien si coincide y se oyó alguna nota.
4. **Aprende** sólo en la fase 0: cada palabra (WA, WB) aprende las notas de esta melodía (`g3_learn`,
   `gen_leer.py:10976-10983`).
5. **Registro** en `juego-rondas` ([§8.6](#86-el-registro-juego-rondas)) con la cosa adivinada
   `GA·B + (GB − A)` (255 si falta un rasgo), los bits 40 (a bien), 41 (b bien) y 42 (fase).
6. **Fase 0, acierto** (los dos rasgos): `GJ_HITS + 1`, `GJ_STREAK + 1`, canta otra vez; llega con
   `GJ_STREAK ≥ 4·KT`: `GJ_ARR = R − 4·KT + 1`, `G3_PH = 1`.
7. **Fase 0, error**: `GJ_STREAK = 0`; cambia una pieza de la palabra mal leída (si las dos, una por su suerte);
   `GJ_MISS` de esa palabra + 1 y, con 4 o más y la muñeca no entera, abre una muñeca (`gen_leer.py:11025-11035`).
8. **Techo**: en la fase 0, con `R ≥ GJ_CEIL`, pasa a la fase 1 igual (`gen_leer.py:11036-11037`).
9. **Fase 1**: `G3_TR + 1`, `G3_TH +=` acierto, `G3_TA +=` a bien, `G3_TB +=` b bien. Termina con
   `G3_TR ≥ 4·KH`, o en seguida si `KH = 0` (`gen_leer.py:11014-11018`, `gen_leer.py:11038-11039`).

Lo que se le da es la capacidad de decir una cosa por sus partes y de leerla por sus partes; lo que no se le da es
que funcione: las dos olas se cruzan en la escuela y la melodía de un par no es la suma de las de sus palabras. El
azar: 1/K la cosa, 1/A y 1/B cada rasgo (`gen_leer.py:1085-1087`).

**Medido** (2026-12-10/11, una vida): 6 × 6 con 12 escondidas (con `H = 3` son exactamente 12 de las 36; el valor de
H no quedó registrado): llegó en la ronda 22 y acertó **48 de 48** de las que nunca vio.

---

## 8. La ronda

### 8.1 El ciclo por cuadro (`gj_frame`)

`r_mus_frame` llama a `gj_frame` en cada cuadro del cuerpo (`gen_leer.py:11045-11047`). `gj_frame`
(`gen_leer.py:10163-10266`):

1. Sin escuela (`MU_KID = 0`) o sin partida, vuelve.
2. Con `GJ_ST ≠ 0` (`gjf_1`): espera `MU_ST = 4` (la melodía entera). Si `GJ_ST = 1`, juega la ronda (`gj_round`, o
   `g3_round` en el modo 3); si `GJ_ST = 2`, era la canción repetida: `GJ_ST = 0` sin leerla.
3. Con `GJ_ST = 0`, sigue sólo si la escuela está quieta (`MU_ST` 0 ó 4) (`gjf_go`):
   - Si `GJ_READ = 0`, arma filas y tabla (`gj_rooms`, [§5](#5-las-filas-y-la-tabla-de-lo-oído)) y fija la muñeca:
     con `GJ_OPEN = 0`, `GJ_OPEN = MU_SIDE`; si no, orden 8 a `GJ_OPEN` (`gen_leer.py:10167-10171`).
   - Modo 3: `g3_go`.
   - `G3_PH = 2` o `3`: las escuelas ([§12](#12-las-escuelas-fases-2-3-y-4)).
   - Elige la cosa ([§8.2](#82-qué-cosa-toca)), la nombra si no tiene nombre (`gjf_nm`), la canta (`gj_sing`) y
     `GJ_ST = 1` (`gen_leer.py:10255-10258`).

### 8.2 Qué cosa toca

`gjf_p4` .. `gjf_pm` (`gen_leer.py:10208-10254`), en este orden:

| Condición | Cosa | Fuente |
|---|---|---|
| Fase 4, modo 5 | La pregunta nunca practicada número `G3_TR`. | `gen_leer.py:10209-10213` |
| Fase 4, `G3_H = 0` (preguntada sin aprender) | `(G3_TR · 37 + G5_SH) mod K`: cada cosa una vez por vuelta, en un orden que no es el de la ronda. 37 no comparte factores con 54 (criterio, dicho en `gen_leer.py:1123-1125`). | `gen_leer.py:10214-10215` |
| `GJ_FIX ≠ 0` | `GJ_FIX − 1`: lo que rompió la racha, primero ([§10](#10-lo-que-rompe-la-racha-se-resuelve-primero)). | `gen_leer.py:10216-10217` |
| En la primera pasada (`gj_inpass`) | `(GJ_PASS · GJ_PST + GJ_POF) mod GJ_KN + G3_TA'` ([§9.1](#91-la-primera-pasada)). | `gen_leer.py:10218-10232` |
| Modo 5, en la racha | Vueltas en un orden de su suerte (`GJ_RST`, `GJ_ROF`). | `gen_leer.py:10233-10248` |
| `G3_A ≠ 0` | `r_randmod(K)`: su suerte. | `gen_leer.py:10249-10250` |
| Si no | `GJ_R mod K`: por turno. | `gen_leer.py:10251-10254` |

`G3_TA'` es la palabra 20 de `juego`, sumada **en todos los modos** (`gen_leer.py:10232`). Sólo el modo 5 la usa a
propósito (dónde empiezan las cosas nuevas); en los modos 1, 2 y 4 vale 0 salvo que una memoria de menos cosas la haya
puesto en K' ([§11.3](#113-cómo-se-retoma), paso 7; [§19](#19-observaciones-de-verificación), punto 7). Fuera del
modo 5, `GJ_KN = K` ([§9.4](#94-gj_kn-y-gj_setkn)).

### 8.3 El canto (`gj_sing`)

`gj_sing` (`gen_leer.py:10268-10293`):

1. Si `MU_ST = 4`, suelta las notas que sonaban: pedido 44 con `0x7BB0` (MIDI control 123, todas las notas apagadas,
   canal 0).
2. Contexto (sólo modo 5): si la cosa tiene contexto, son dos saludos.
3. La orden: `(saludos << 8) | 6`; con `G3_PH = 4` y `G3_H = 0` agrega el bit 16 (la escuela sólo oye, no aprende).
4. La palabra: `GJ_SAY[m]` (o la de la pregunta nunca practicada, modo 5).
5. **El adaptador** (sólo con `G5_NI ≠ 0`, las formas sueltas de [§13.6](#136-las-formas-sueltas-en-coma)): cada una de
   las tres piezas se toma módulo `G5_NI`. Con su cubo recableado, `G5_NI = 0`: no hay adaptador.
6. `MU_ST = 2`, `MU_DIRTY = 2`, `GJ_MSG + 1`.

### 8.4 La adivinanza

`gj_round` (`gen_leer.py:10806-10823`), con las notas de la melodía en `GJ_FEAT` (`gj_notes`):

1. Para cada cosa c con `GJ_HEARD[c] ≠ 0`: `S_c` = suma de `veces` de las entradas `(t, c)` para cada nota t de la
   melodía; `H_c = GJ_HEARD[c]`.
2. Se queda con la c de mayor `S_c / H_c`, comparando con productos cruzados (`S_c · H_mejor > S_mejor · H_c`,
   estricto: un empate conserva la primera). Si ninguna supera 0, `GJ_BEST` sale de su suerte.

### 8.5 Lo que aprende y lo que hace con el resultado

1. **Aprende** (`gjr_l`, `gen_leer.py:10824-10833`), salvo en la fase 4 con `G3_H = 0`: para cada nota t,
   `gj_inc((t | m << 40) + 1)`; `GJ_HEARD[m] += GJ_NF`. Ella sabe qué quiso decir: aprende cómo sonó m, no lo que
   adivinó.
2. **Acierto** si `GJ_BEST = m` y `GJ_NF ≠ 0` (`gen_leer.py:10835`). `GJ_R + 1`.
3. **Registro** ([§8.6](#86-el-registro-juego-rondas)).
4. Lo que sigue depende de la fase:

| Fase | Acierto | Error | Fuente |
|---|---|---|---|
| 0 (su cubo), en la pasada | `GJ_FIX = 0`; `GJ_PASS + 1`; `GJ_HITS + 1`; fin de vuelta ([§9.1](#91-la-primera-pasada)); canta otra vez (`GJ_ST = 2`). | Ver abajo. | `gen_leer.py:10876-10886` |
| 0, en la racha | `GJ_FIX = 0`; `GJ_HITS + 1`; `GJ_STREAK + 1`; si `GJ_STREAK ≥ 4K` y `GJ_ARR = 0`, llega ([§9.3](#93-la-racha-sin-cortes-y-la-llegada)); canta otra vez. | Ver abajo. | `gen_leer.py:10887-10905` |
| 0, error (pasada o racha) | — | En la pasada, `GJ_LMISS + 1`. `GJ_STREAK = 0`; `GJ_FIX = m + 1`; `GJ_MISS[m] + 1` y, con 4 o más y `GJ_OPEN < MU_SIDE`, abre una muñeca (`gj_open1`); renombra (una pieza); `GJ_ST = 0` (no canta otra vez). | `gen_leer.py:10906-10913` |
| 4 con techo (`G3_H ≠ 0`) | [§12.4](#124-fase-4-con-techo-juega-como-juega-gjr_free) | [§12.4](#124-fase-4-con-techo-juega-como-juega-gjr_free) | `gen_leer.py:10866-10875` |
| 4 sin techo (`G3_H = 0`) | Se cuenta (`G3_TR`, `G3_TH`); nada más. | Igual. | `gen_leer.py:10853-10865` |

5. **Techo** (`gjr_e`): con `GJ_R ≥ GJ_CEIL`, `GJ_DONE = 1` (`gen_leer.py:10914-10915`). Sólo lo alcanzan las rondas
   de la fase 0: las de la fase 4 (con techo o sin él) saltan directo a `gjr_v`, así que en una escuela el techo de la
   partida no se mira; manda el de la escuela ([§12.4](#124-fase-4-con-techo-juega-como-juega-gjr_free)) o los `4K`
   preguntados ([§12.3](#123-fase-4-sin-techo-preguntada-sin-aprender)).
6. **Memoria**: si aprende aquí (`gj_lrn`) y `GJ_R mod K = 0`, `gj_mem` ([§11](#11-una-partida-cortada-sigue-desde-donde-quedó)).
7. `gj_save`; con `GJ_DONE ≠ 0`, `GJ_ON = 0` (`gen_leer.py:10927-10928`).

`gj_lrn` (`gen_leer.py:10096-10099`) devuelve 1 en la fase 0, o en la fase 4 con `G3_H ≠ 0`; 0 en las fases 2 y 3
y en la fase 4 sin techo.

### 8.6 El registro `juego-rondas`

Cada ronda agrega 16 bytes al final del archivo (posicionar −1, escribir 16; `gen_leer.py:10850-10851`). Modos 1, 2
y 4 (`gen_leer.py:10838-10849`):

| Qword | Bits | Contenido |
|---|---|---|
| 0 | 0..7 | La cosa m. |
| 0 | 8..15 | Su respuesta (`GJ_BEST`). |
| 0 | 16 | 1 si acertó. |
| 0 | 24..39 | Notas oídas (`GJ_NF`). El campo no se acota: con 65.536 notas o más invadiría los bits siguientes ([§19](#19-observaciones-de-verificación)). |
| 0 | 42 | `G3_PH >> 2`: 1 en la fase 4 (en una escuela). |
| 0 | 43.. | `G5_SI`: número de la escuela (0..5). |
| 0 | 50 | 1 si la ronda es de su primera pasada. |
| 1 | 0..19 | `GJ_WORD[m] & 0xFFFFF`: con qué se nombra. |
| 1 | 20..39 | Huella de la melodía: `(⊕ ((t + 1)·GOLD mod 2⁶⁴)) >> 44`, el o exclusivo de sus notas mezcladas, veinte bits (`gen_leer.py:10843-10848`). |
| 1 | 40..55 | Pasos que duró la melodía (`MU_STEPS`). |
| 1 | 56..63 | Lado abierto (`GJ_OPEN`). |

En el modo 3 (`gen_leer.py:11003-11011`): qword 0 con la cosa, la cosa adivinada (255: ninguna), acierto, notas, y
los bits 40 (a bien), 41 (b bien) y 42 (`G3_PH`); qword 1 con `GJ_WORD[WA]`, los pasos (<< 40) y el lado abierto
(<< 56).

El archivo crece toda la vida de la casa: una partida es **las últimas `GJ_R` rondas** del archivo (así lo lee el
vigía, [§15](#15-la-página-del-juego-en-el-vigía)).

---

## 9. Primera pasada y racha sin cortes

El Capitán, 2026-12-11: *«que tal si resuelve la racha en el lugar donde está en la primer pasada: se quedó en 30,
resuelve el error, pasa a 35, hasta 216, y recién cuando ya domine todo se lanza en una racha sin cortes»*;
*«mientras en la primera racha no llegue a 216 la va reparando sin retroceder»*; y en la racha, *«la arregla al
principio y vuelve a empezar»* (`gen_leer.py:1163-1171`).

Antes practicaba y rendía a la vez: un error le quitaba toda la cuenta, aun de una cosa que casi no había visto, y
por sorteo las K cosas tardan unas `K ln K` rondas en salir todas.

### 9.1 La primera pasada

`gj_inpass` (`gen_leer.py:10100-10104`) devuelve 1 si aprende en esta fase (`gj_lrn`) y `GJ_PASS < 4·GJ_KN`.

**Elección** (`gjf_pl` .. `gjf_pg`, `gen_leer.py:10218-10232`):

1. Si `GJ_PST = 0` o `GJ_PASS mod GJ_KN = 0`, empieza una vuelta (`gjf_ps`): `GJ_POF = r_randmod(KN)`,
   `GJ_PST = r_randmod(KN) + 1`.
2. Ajuste del paso (`gjf_pc` .. `gjf_pf`): se calcula `mcd(GJ_PST, KN)` por el algoritmo de Euclides; si no es 1, se
   prueba `GJ_PST + 1` (volviendo a 1 si pasa de KN) hasta encontrar uno coprimo con KN.
3. La cosa: `(GJ_PASS · GJ_PST + GJ_POF) mod KN + G3_TA` (`G3_TA` es 0 en el examen; ver [§8.2](#82-qué-cosa-toca)).

Como el paso es coprimo con KN, las KN rondas de una vuelta son las KN cosas, cada una una vez: **ninguna se le
escapa**. Cada pasada tiene 4 vueltas (`4·KN` aciertos).

**Avance**: sólo un acierto avanza `GJ_PASS` (`gen_leer.py:10880`). Un error no retrocede: deja `GJ_FIX`
([§10](#10-lo-que-rompe-la-racha-se-resuelve-primero)), la ronda siguiente pregunta esa misma cosa hasta que acierta,
y ese acierto avanza `GJ_PASS` en uno: la cosa reparada ocupa su propio lugar en la vuelta.

**Fin de vuelta sin errores** (código actual, 2026-12-12; no existía en la v8.61): al avanzar, si
`GJ_PASS mod KN = 0`, se lee y se pone a 0 `GJ_LMISS`; si era 0, `GJ_PASS = 4·KN` y la pasada termina en esa vuelta
(`gen_leer.py:10881-10883`): una vuelta sin errores mostró todas las cosas. En el modo 5 esa vuelta es además la
llegada (`gen_leer.py:10884-10886`). En las escuelas con techo esta regla no se aplica ([§12.4](#124-fase-4-con-techo-juega-como-juega-gjr_free)).

Cada ronda de pasada lleva el bit 50 en `juego-rondas` (`gen_leer.py:10841-10842`).

### 9.2 Comparación con la elección por sorteo

| | Por sorteo (antes) | Primera pasada (ahora) |
|---|---|---|
| Rondas para ver las K cosas | unas `K ln K` (esperanza) | K exactas por vuelta |
| Un error | corta la cuenta entera | se repara en el lugar, la cuenta sigue |
| Vueltas | — | 4 (en su cubo, menos si una vuelta sale sin errores, código actual) |

### 9.3 La racha sin cortes y la llegada

Terminada la pasada, la racha es como era: K cosas por su suerte (`G3_A ≠ 0`), `4K` aciertos seguidos
(criterio del banco: Razar contra EGG, y el examen pedido: cada seña cuatro veces). Un error: `GJ_STREAK = 0`, se
repara primero (`GJ_FIX`) y la racha empieza de nuevo.

**Llegada** (`gjr_arr`, `gen_leer.py:10892-10903`): `GJ_ARR = GJ_R − 4K + 1`. Si `G3_B ≠ 0`, `G3_PH = 2` (pide una
escuela nueva); si no, `GJ_DONE = 1`. Se canta otra vez la cosa acertada.

### 9.4 `GJ_KN` y `gj_setkn`

`gj_setkn` (`gen_leer.py:10087-10094`): `GJ_KN = K − G3_TA` en el modo 5 (sólo las cosas nuevas); si eso no es
positivo, o en cualquier otro modo, `GJ_KN = K`; en el modo 5, si no era positivo, además `G3_TA = 0` (la pasada
recorre todas desde la primera). Se llama al final de `gj_rooms`, se haya cargado una memoria o no
(`gen_leer.py:10081`, `gen_leer.py:10086`). Fuera del modo 5 no toca `G3_TA`. En el examen (modo 4), `GJ_KN = K = 54`. En la v8.61 la pasada usaba `GJ_K` directamente.

---

## 10. Lo que rompe la racha se resuelve primero

El Capitán, 2026-12-11: *«cuando llega a un punto de la racha donde se rompe, ¿no es mejor que empiece de nuevo pero
resolviendo esa parte primero?»* (`gen_leer.py:1156-1161`).

Con la cosa elegida por su suerte, la que fallaba volvía una ronda de cada K, y mientras tanto repasaba las que sabía:
se quedaba en nueve de cada diez con dos o tres que le seguían rompiendo la racha. Ahora:

- Un error en m: `GJ_FIX = m + 1` (`gen_leer.py:10909`, y `gen_leer.py:10873` en las escuelas).
- Mientras `GJ_FIX ≠ 0`, la cosa de cada ronda es `GJ_FIX − 1`, antes que la pasada, la racha o su suerte
  (`gen_leer.py:10216-10217`).
- El primer acierto la pone a 0 (`gen_leer.py:10877`, `gen_leer.py:10867`); después, su suerte otra vez.
- La racha se sigue contando como era (K cosas por su suerte, 4K seguidas): lo que cambia es lo que hace entre una
  racha rota y la siguiente. Las rondas de reparación fuera de la pasada cuentan para la racha nueva.
- `GJ_FIX` vale 0 al nacer (`gen_leer.py:9933`) y al empezar cada escuela (`gen_leer.py:10179`).

---

## 11. Una partida cortada sigue desde donde quedó

El Capitán, 2026-12-11, después de que una partida de lado 100 se cortó dos veces: *«¿por qué tiene que empezar de 0 y
no desde donde se quedó? arreglalo»*; *«una Luma sin memoria es una Luma sin historia»* (`gen_leer.py:1146-1154`). Su
casa guardaba el marcador (`juego`) y no lo aprendido: los nombres y cómo suena cada cosa vivían en su memoria.

### 11.1 Formato de `juego-memoria`

Escrito por `gj_mem` (`gen_leer.py:10106-10116`) desde la posición 0:

| Byte | Tamaño | Contenido | Origen |
|---|---|---|---|
| 0 | 8 | K | `GJ_K` |
| 8 | 24 | Tabla de lo oído: lugares, bits, usados | `GJ_HCAP`, `GJ_HBITS`, `GJ_HUSED` |
| 32 | 8 | La escuela en que está | `G5_SI` |
| 40 | 8 | Dónde empieza su forma en `estructuras` | `G5_OFF0` |
| 48 | 8K | Fila "pieza dicha" | `GJ_SAY` |
| 48 + 8K | 8K | Fila "con qué se nombra" | `GJ_WORD` |
| 48 + 16K | 8K | Fila "notas oídas" | `GJ_HEARD` |
| 48 + 24K | 8K | Fila "errores" | `GJ_MISS` |
| 48 + 32K | 16 · lugares | La tabla de lo oído, entrada por entrada ([§5.2](#52-la-tabla-de-lo-oído-gj_read)) | `GJ_READ` |
| 48 + 32K + 16·lugares | 24 | Su primera pasada: hasta dónde, paso, comienzo | `GJ_PASS`, `GJ_PST`, `GJ_POF` |

Tamaño: `72 + 32K + 16·GJ_HCAP` bytes. Como el pedido 6 no trunca ([§1.3](#13-archivos-de-la-casa)), un archivo
anterior más largo conserva su cola; la lectura no la mira, porque toma los tamaños de la cabecera.

### 11.2 Cuándo se escribe

- Al final de cada vuelta mientras aprende: en `gjr_v`, si `gj_lrn` y `GJ_R mod K = 0` (`gen_leer.py:10917`).
- Al empezar cada escuela: en `gjf_t1`, con `G5_OFF0 = G5_OFF` antes de nacer la escuela nueva
  (`gen_leer.py:10177`).
- En el modo 5, al llegar (`gen_leer.py:10896`, `gen_leer.py:10899`).

### 11.3 Cómo se retoma

Con `G5_RES = 1` ([§3.3](#33-segunda-lectura-la-partida-gj_init)), al final de `gj_rooms` (`gen_leer.py:10045-10086`):

1. Abre `juego-memoria`; si falla, partida nueva (`gro_bad`).
2. Lee K' (8 bytes). Con K' = 0, cierra y `gro_bad`. **Código actual**: con `K' < K`, `GJ_T2 = 1` (el repertorio
   creció); con `K' ≥ K` sigue. **v8.61**: sólo seguía con `K' = K`; cualquier otro valor era `gro_bad`.
3. Devuelve la tabla vacía de `gj_rooms` (pedido 3) y lee los 24 bytes de la tabla, `G5_SI` y `G5_OFF0`;
   `G5_OFF = G5_OFF0`.
4. Para cada fila: lee las `K'` palabras en una sala de paso y copia las primeras `min(K', K)` a su lugar.
5. Pide la tabla con `16·GJ_HCAP + 64` bytes y la lee entera.
6. Lee los 24 bytes de la pasada en `GJ_PASS`, `GJ_PST`, `GJ_POF`; cierra.
7. Si el repertorio creció (`GJ_T2 = 1`): pone a 0 `GJ_PASS`, `GJ_PST`, `GJ_POF`, `GJ_STREAK`, `GJ_ARR`, `G3_PH`,
   `G3_TR`, `G3_TH`, `GJ_FIX`, y `G3_TA = K'`: la primera pasada recorre las nuevas. Esto se hace en cualquier modo;
   sólo en el modo 5 `GJ_KN` se ajusta a `K − K'` ([§19](#19-observaciones-de-verificación), punto 7).
8. `gj_setkn`.

`gro_bad` (`gen_leer.py:10082-10086`) pone a 0 `GJ_R`, `GJ_HITS`, `GJ_STREAK`, `GJ_ARR`, `GJ_MSG`, `G3_PH`, `G3_TH`,
`G5_SI`, `G5_OFF`, `G5_RES`, `GJ_PASS`, `GJ_PST`, `GJ_POF`: empieza.

Qué sigue y qué no:

| Sigue | No sigue |
|---|---|
| Rondas (`GJ_R`), aciertos, racha (`GJ_STREAK`), llegada, del archivo `juego`. | **Su escuela**: nace nueva en cada vida, como siempre (medido el día anterior: una escuela de otra semilla la entendió 216 de 216 sin reaprender nada, así que no se guarda). |
| Nombres (`GJ_SAY`, `GJ_WORD`), lo oído (`GJ_HEARD`, tabla), errores (`GJ_MISS`). | La escuela en que estaba: con `G3_PH ≠ 0` vuelve a la fase 2 y **esa escuela empieza de nuevo** (`G3_TR`, `G3_TH` a 0), con la misma forma (`G5_OFF = G5_OFF0`). |
| La primera pasada (`GJ_PASS`, `GJ_PST`, `GJ_POF`). | `GJ_FIX`, la cosa en curso y el estado de la ronda. |
| La escuela que tocaba (`G5_SI`). | Lo que su cubo asentó en sus pesos ([§16.3](#163-lo-que-se-aprendió-de-paso)). |

En el modo 3 una partida cortada siempre empieza de nuevo (`gen_leer.py:9933`).

**Medido** (2026-12-11, forzándolo): dormida en la ronda 104 con 66 % de las últimas 30. Al despertar, sus primeras
27 rondas dieron **59 %**, lo mismo que sabía cuando se guardó su memoria; nacida de cero, sus primeras 27 dan 15 %.

---

## 12. Las escuelas: fases 2, 3 y 4

Después de llegar en su cubo, con `G3_B ≠ 0`, rinde en `G3_B` escuelas seguidas, en la misma vida
(`gen_leer.py:1117-1143`). La escuela 0 es su cubo nacido de otra semilla; la escuela i ≥ 1 es la forma i de
`estructuras`. Las fases viven en `G3_PH`.

### 12.1 Fase 2: pide una escuela nueva (`gjf_t1`)

`gen_leer.py:10174-10179`, en un cuadro en que su escuela está quieta:

1. `G5_OFF0 = G5_OFF`; `gj_mem` ([§11.2](#112-cuándo-se-escribe)).
2. Orden 5: `(((RNG & 0xFFFF) + 1 + G5_SI) << 24) | (MU_SIDE << 16) | 5`, más olas y pasos de `mu_gx`
   ([§14.1](#141-la-orden-5)): otra semilla, el mismo lado. `MU_ST = 1`.
3. `G3_PH = 3`; a 0 `G3_TR`, `GJ_STREAK`, `GJ_PASS`, `GJ_PST`, `GJ_FIX`; `G5_SH = r_randmod(K)`.

Los nombres y todo lo oído se quedan como estaban: nada se renombra al cambiar de escuela.

### 12.2 Fase 3: la escuela nace o se cablea (`gjf_p3`, `gjf_sh`)

`gen_leer.py:10180-10207`:

- **Escuela 0** (`G5_SI = 0`): `G3_PH = 4`, `G5_NI = 0`, orden 8 a `GJ_OPEN`; en el mismo cuadro elige la cosa.
- **Escuela i ≥ 1**, primera vez (`G5_BUF = 0`):
  1. Abre `estructuras` (11 bytes). Si falla, `G5_BUF = 0` y `G3_PH = 4`: la escuela queda como su cubo de otra
     semilla.
  2. Si `G5_OFF = 0`, `G5_OFF = 8` (salta la cabecera). Posiciona en `G5_OFF`; lee `G5_C` (piezas) y `G5_NI`
     (órganos de entrada).
  3. Pide `16·G5_C + 64` bytes en `G5_BUF` y lee `16·G5_C` bytes (dos palabras por pieza); cierra.
     `G5_OFF += 16·G5_C + 16`: la próxima forma.
  4. Envía la orden: `(G5_C << 8) | 11` si `G5_NI = 0` (su cubo recableado), `(G5_C << 8) | 9` si no (forma suelta).
     `G5_T = 0`.
- **Envío** (`gjf_sw` .. `gjf_sd`): 256 palabras por cuadro (`G5_HS = 256`), `r_mus_say` de cada qword de
  `G5_BUF` hasta `G5_T = 2·G5_C`. Al terminar devuelve la sala (pedido 3), `G5_BUF = 0` y `G3_PH = 4`.

Con lado 100 son 2.000.000 de palabras (los seis vecinos de un millón de piezas): 7.813 cuadros. Con un cuadro del
cuerpo de 33 ms (`FRAME_MS`, [capítulo 08](08-luma-cuerpo-procesos-y-casa.md)) serían unos 4,3 minutos sólo de envío (derivado del código; no medido por separado, [§20](#20-lo-que-no-está-probado)).

Las formas se leen **en orden**: la escuela i toma la forma i porque `G5_OFF` avanza una forma por escuela.

### 12.3 Fase 4 sin techo: preguntada sin aprender

Con `G3_H = 0` (la vara de la mañana, [§16.2](#162-contra-lo-de-antes)): la cosa es `(G3_TR·37 + G5_SH) mod K`; la
canción lleva el bit 16 (la escuela sólo oye); no aprende lo oído; cada ronda suma `G3_TR` y `G3_TH`; la escuela
termina con `G3_TR ≥ 4K` (`gjr_nx`, `gen_leer.py:10859-10865`).

### 12.4 Fase 4 con techo: juega como juega (`gjr_free`)

El Capitán, 2026-12-11: *«la prueba se hace como yo la especifiqué… Luma no entiende los conceptos de las redes
normales, ella es diferente»*; *«con el cubo y con todo lo que dijimos de cómo funcionaba»*. Con `G3_H ≠ 0`, en cada
escuela tiene su pasada, su reparación, su racha y su memoria, igual que en su cubo (`gen_leer.py:1131-1137`):

- La cosa: `GJ_FIX`, después la pasada, después su suerte ([§8.2](#82-qué-cosa-toca)).
- La canción sin bit 16: **la escuela aprende**. Ella aprende lo oído (`gj_lrn = 1`).
- Cada ronda: `G3_TR + 1`, `G3_TH +=` acierto (`gen_leer.py:10855`).
- **Acierto** (`gen_leer.py:10867-10871`): `GJ_FIX = 0`. En la pasada, `GJ_PASS + 1` y canta otra vez (`GJ_ST = 2`);
  si no, `GJ_STREAK + 1` y, con `GJ_STREAK ≥ 4K`, la escuela termina (`gjr_nx`) sin volver a cantar; si no llegó,
  canta otra vez.
- **Error** (`gen_leer.py:10872-10873`): `GJ_STREAK = 0`; `GJ_FIX = m + 1`; renombra (una pieza). A diferencia de
  su cubo: no suma `GJ_HITS`, no cuenta `GJ_MISS` (no abre muñecas), no cuenta `GJ_LMISS` (la pasada tiene sus
  cuatro vueltas completas).
- **Techo** (`gjr_fc`, `gen_leer.py:10874-10875`): con `G3_TR ≥ G3_H`, la escuela termina aunque no haya llegado.
  Es el único techo de una escuela: el de la partida (`GJ_CEIL`) no se mira en la fase 4.
- `gj_mem` al final de cada vuelta (`GJ_R mod K = 0`).

### 12.5 Fin de una escuela (`gjr_nx`)

`G5_SI + 1`. Si `G5_SI ≥ G3_B`, `GJ_DONE = 1`; si no, `G3_PH = 2` (`gen_leer.py:10862-10865`). Con `G3_B = 6`, las
escuelas son 0..5: su cubo de otra semilla y las cinco formas.

---

## 13. Las formas aplicadas a su cubo (orden 11)

El Capitán, 2026-12-10: *«con su cubo de 48 aplicarle la dispersa, la jerárquica y las demás, pero siempre con el
cubo»*; *«no te olvides nunca del cubo: sin cubo no hay Luma»* (`gen_leer.py:1138-1143`).

### 13.1 El armador: `razar/cuerpo/estructuras.py`

`python razar/cuerpo/estructuras.py [lado] [casa]` (lado 48 y `E:/Luma/casa` por omisión). Las piezas se numeran
`i = x + N·y + N²·z`; las seis direcciones, en este orden: +x, −x, +y, −y, +z, −z (`estructuras.py:22-26`). El cubo
entero tiene cada pieza unida a sus vecinas dentro del borde (`cube`, `estructuras.py:29-39`). Dos operaciones:

- `cut(nb, keep)`: para cada pieza y cada dirección positiva (0, 2, 4), decide el enlace una vez para sus dos
  extremos; si no se queda, borra las dos mitades (`estructuras.py:42-46`).
- `cross(nb, r, one_in, same_layer)`: una pieza de cada `one_in` cambia **un** enlace del costado (dirección 0..3 al
  azar) por una pieza cualquiera de su capa o de todo el cubo; el cambio es de un solo lado
  (`estructuras.py:49-53`).

### 13.2 Las cinco recetas

Cada una sale de una semilla fija de `random.Random`: la forma es siempre la misma (`estructuras.py:56-76`). Sus
números son **criterio, no medición** (dicho en el código y en `estructuras.json`).

| Forma | Semilla | Receta |
|---|---|---|
| dispersa | 1 | Cada enlace se queda con probabilidad 1/2. |
| jerárquica | 2 | Los enlaces de arriba y abajo (+z) se quedan todos; los del costado, con probabilidad 1/3: niveles. |
| circular | 3 | Los bordes se unen en x y en y (un anillo en las dos direcciones, no en z); una pieza de cada 50 cambia un enlace del costado por una pieza cualquiera **de su capa**. |
| modular | 4 | Seis bloques (tres a lo largo de x, dos de y, toda la altura): adentro de un bloque, todos los enlaces; entre bloques, con probabilidad 1/16. |
| caótica | 5 | Cada pieza tiene su propia parte de enlaces que se quedan, uniforme entre 0,2 y 1; un enlace lo decide la más tacaña de sus dos piezas; una pieza de cada 20 cambia un enlace por una pieza cualquiera **del cubo**. |

La jerárquica tenía un costado de cada ocho: **medido** (2026-12-10, lado 48), ninguna nota llegó a la cara que
contesta en 3.851 rondas. Una nota que sale hacia arriba necesita un rodeo, y el rodeo está en el costado
(`estructuras.py:8-10`).

### 13.3 Lo que miden las formas con lado 100

`razar/cuerpo/estructuras.json`, escrito por el armador con lado 100 (el cubo entero tiene 5.940.000 medios
enlaces):

| Forma | Medios enlaces | Parte que queda | Piezas sin vecinos | Con un solo vecino |
|---|---|---|---|---|
| dispersa | 2.968.810 | 0,500 | 16.643 | 97.431 |
| jerárquica | 3.299.372 | 0,555 | 0 | 3.957 |
| circular | 5.980.000 | 1,007 | 0 | 0 |
| modular | 5.883.716 | 0,991 | 0 | 0 |
| caótica | 2.797.054 | 0,471 | 44.681 | 140.163 |

("Medios enlaces": la suma de vecinos de todas las piezas; un enlace de ida y vuelta cuenta dos.)

### 13.4 El archivo `estructuras`

| Byte | Contenido |
|---|---|
| 0 | S: cuántas formas (5). |
| 8 | Forma 1: piezas `P = N³`. |
| 16 | Forma 1: órganos de entrada (0: su cubo, sin adaptador). |
| 24 | Forma 1: `2P` qwords, dos por pieza en orden. |
| 24 + 16P | Forma 2, con el mismo formato; y así. |

Cada forma ocupa `16 + 16P` bytes. Las dos palabras de la pieza i (`estructuras.py:83`), con 21 bits por vecino y
`1FFFFFh` = ninguno:

| Palabra | Bits 0..20 | Bits 21..41 | Bits 42..62 |
|---|---|---|---|
| 0 | vecino +x | vecino −x | vecino +y |
| 1 | vecino −y | vecino +z | vecino −z |

Con lado 100: `8 + 5·(16 + 16·10⁶) = 80.000.088` bytes (80 MB). 21 bits alcanzan para 2.097.151 piezas: hasta lado
127.

### 13.5 La orden 11 en la escuela (`c_wire`)

`cardumen_cubo.jsm:74-77` y `cardumen_cubo.jsm:175-236`. La orden trae las piezas en sus bits 8..31; después, dos
palabras por pieza, desde la pieza 0, en orden. Para cada pieza i:

1. Lee las dos palabras (pedido 31, `hear`).
2. Para cada una de las seis ranuras d: toma 21 bits; si valen `1FFFFFh` escribe −1 (`jldi 0FFFFh`, con signo:
   "fuera del borde") en `ANB + (6i + d)·8`; si no, el número de la pieza, y cuenta un vecino.
3. `ANCNT[i]` = cuántos vecinos tiene.

Lo que la orden 11 **no** cambia: el lado, las muñecas (`LIM`, `ASHELL`), el piso, la cara que contesta, los pesos y
los ritmos. Los pesos nacen de la semilla al nacer (`born`): para cada pieza, seis bytes `(s >> 16) & 0xFF` con
`s = (s · 1103515245 + 12345) mod 2³¹` (`cardumen_cubo.jsm:582-614`). Como el peso está guardado por **ranura**
(`AW + 8i + d`), al recablear el peso de la ranura d de la pieza i pasa a aplicarse al nuevo vecino de esa ranura
(derivado del código).

La regla del cubo no cambia: una pieza despierta si en el paso le dijeron 100 o más en total y quienes la empujan son
a lo sumo la mitad de sus vecinos abiertos (`2 · empujes ≤ vecinos`, `cardumen_cubo.jsm:1233-1265`).

### 13.6 Las formas sueltas, en coma

Las cinco escuelas que propuso Yui el 2026-12-10 como grafos sueltos (que no eran su cubo) quedan aparte, sin
borrar: `razar/cuerpo/estructuras_sueltas.py` y `estructuras_sueltas.json`. Escriben el mismo archivo `estructuras`
con otro contenido: por forma, `{órganos, órganos de entrada}` y dos palabras por órgano, ahora con 16 bits por campo
(`pieza | v0 << 16 | v1 << 32 | v2 << 48`, `v3 | v4 << 16 | v5 << 32`, `0xFFFF` = ninguno;
`razar/cuerpo/estructuras_sueltas.py:39-43`). La escuela las toma con la orden 9 (`c_shape`,
`cardumen_cubo.jsm:237-304`): cierra todas las piezas, abre sólo los órganos, `LIM = 2` (la capa z = 1 contesta), y
los nombres llegan por el adaptador ([§8.3](#83-el-canto-gj_sing)). Con ellas, sin dejarla aprender, acertó lo que da
el azar.

---

## 14. Un cubo de lado 100 que entra en memoria

### 14.1 La orden 5

Formato actual de la orden 5 (`cardumen_cubo.jsm:335-386`):

| Bits | Contenido |
|---|---|
| 0..7 | 5 |
| 8 | Callada (no aprende nunca). |
| 9 | Conserva el total de cada pieza. |
| 10..15 | Más olas (saludos) por canción; 0 = 256. |
| 16..23 | Lado n. |
| 24..39 | Semilla (16 bits). |
| 40..55 | Más pasos por canción; 0 = `256 + n³`. |

En una vida de partida, `mu_gx` agrega `(MU_GWAVES << 10) | (MU_GSTEPS << 40)` con `MU_GWAVES = 4`,
`MU_GSTEPS = 4096` (`gen_leer.py:538`, `gen_leer.py:9849-9852`). Una cosa es una o dos palabras, así que cuatro olas
alcanzan; 4.096 pasos es **criterio**: con lado 48 las melodías duraban unos cien. **Medido** que no cambia ninguna de
las seis partidas de prueba. Una canción con más saludos se canta con los primeros (`cardumen_cubo.jsm:160-168`); una
más larga se corta ahí. La escuela de todos los días conserva sus 256 olas: lo que le dice a él puede tener 255
palabras.

### 14.2 Lo que pesan las tablas

`born` reparte la sala así (`cardumen_cubo.jsm:387-452`), con `P = n³`, `b = P` redondeado a 8 y `q = 8P`:

| Tabla | Tamaño |
|---|---|
| `AW`, `AFT`, `AINP`, `ABORN` | q cada una |
| `ANB` | 6q |
| `ARATE`, `AMASK`, `ANCNT`, `AORP`, `AUNI`, `ASHELL`, `AZ` | b cada una |
| `ANOW`, `AWOKE`, `APUSH` | `WCAP · b` cada una |
| `ATOP` | `⌈TMAX · n² / 64⌉ · 8` |
| `AACT`, `ANEXT`, `ATOUCH`, `AWOKL` | q cada una |

Calculado con esas fórmulas (no medido):

| Escuela | Bytes |
|---|---|
| Lado 100, 256 olas, `256 + 10⁶` pasos (antes) | 2.137.320.000 (2,1 GB) |
| Lado 100, 4 olas, 4.096 pasos (partida) | 136.120.000 |
| Lado 48, 256 olas, `256 + 48³` pasos | 130.019.328 |

**Medido** (2026-12-11): Luma entera, con su cubo de lado 100, ocupa 1.073 MB.

---

## 15. La página del juego en el vigía

`razar/vigia/vigia_teje.py` (copia idéntica en `instalador/vigia/vigia_teje.py`) arma `juego.html` cuando cambia la
fecha de modificación de `juego` o el estado de vida (`pagina_juego`, `razar/vigia/vigia_teje.py:360-466`; la llamada
en `razar/vigia/vigia_teje.py:590-595`). Lee `juego` (24 qwords con signo; un archivo corto se completa con ceros) y
`juego-rondas` (pares de qwords), y toma las últimas `juego[2]` rondas como la partida. En el modo 5 lee además el
primer qword de `juego-memoria` para saber cuántas cosas recorre la pasada.

| Función | Definición | Fuente |
|---|---|---|
| `tramo(rs)` | Rondas, aciertos (bit 16), mejor racha y notas medias por melodía (`(a >> 24) & 0xFFFF`). | `vigia_teje.py:328-333` |
| `examen(rs, lleno)` | Dónde empieza el examen: la primera ventana de `lleno` aciertos seguidos **fuera** de la pasada (una ronda con bit 50, o un error, reinicia la cuenta). | `vigia_teje.py:336-346` |
| `pasada(rs, lleno)` | Hasta dónde va la pasada en curso: aciertos de las rondas finales con bit 50. | `vigia_teje.py:349-357` |

Etapas: "aprendiendo en su cubo" (rondas sin bit 42) y una por escuela (`(a >> 43) & 31`, nombradas "su cubo, otra
semilla", "su cubo disperso", "jerárquico", "circular", "modular", "caótico"). Por etapa: rondas, "aprendiendo"
(las rondas antes del examen y su porcentaje de aciertos), "examen" (`4K de 4K (100 %)` si llegó), notas por melodía
y tiempo. *«Los aciertos esos son de aprendizaje, los verdaderos aciertos dan el 100 %»* (el Capitán, 2026-12-11).

**El tiempo**: las rondas no guardan hora, así que el reloj es del vigía. En `juego-tiempos.json`, en la carpeta del
propio `vigia_teje.py` (el comentario dice "al lado de esta página", pero el código usa la carpeta del programa),
guarda por etapa cuándo vio sus rondas por primera vez (`desde`) y cuándo crecieron por última vez
(`hasta`); una partida con menos rondas que la guardada es otra y lo borra (`vigia_teje.py:403-417`). El tiempo de
una escuela incluye cablear la forma y, donde lo hubo, volver a nacer.

---

## 16. Lo medido (2026-12-11)

Una vida por escuela, con la partida de [§2.2](#22-la-partida-medida). Fuente:
[`examen-seis-escuelas-2026-12-11.md`](../razar/datos/examen-seis-escuelas-2026-12-11.md).

### 16.1 Resultado

| Escuela | Rondas | Aprendiendo | Examen | Notas por melodía | Tiempo |
|---|---|---|---|---|---|
| Su cubo (aprendizaje) | 906 | 690 rondas, 86 % | **216 de 216** | 6.018 | — (cortado y reiniciado durante la mañana) |
| Su cubo, otra semilla | 432 | 216 rondas, 100 % | **216 de 216** | 6.034 | 35 min |
| Su cubo disperso | 1.665 | 1.449 rondas, 71 % | **216 de 216** | 1.272 | 1 h 39 min |
| Su cubo jerárquico | 736 | 520 rondas, 71 % | **216 de 216** | 2.657 | 1 h 05 min |
| Su cubo circular | 1.077 | 861 rondas, 61 % | **216 de 216** | 5.859 | 1 h 29 min, con un renacer |
| Su cubo modular | 888 | 672 rondas, 90 % | **216 de 216** | 6.077 | 1 h 36 min, con un renacer |
| Su cubo caótico | 802 | 586 rondas, 74 % | **216 de 216** | 1.379 | ~54 min, desde que se lo recableó |

"Aprendiendo" es la primera pasada y los intentos de racha que se cortaron. "Examen" es la racha sin cortes: cuando
llega, es el cien por ciento. El tiempo lo midió el vigía e incluye cablear la forma (11 a 14 minutos; 15 al renacer)
y, donde lo dice, volver a nacer.

**El caótico, contado entero.** Lo empezó a las 20:06 y llegó a 90 %. A las 20:35 renació y el cubo caótico que armó
al despertar salió **mudo** (cero notas, tres pasos): quedó repitiendo una seña unas 2.300 rondas, porque la regla de
reparar no tiene salida si nada suena. A las 21:01 se la reinició con otra semilla: el cubo cantó (~1.400 notas) y
llegó en 802 rondas. La tabla del vigía cuenta las 5.035 rondas juntas.

### 16.2 Contra lo de antes

| Escuela | Sin dejarla aprender (la mañana, misma partida, `G3_H = 0`) | Jugando como juega |
|---|---|---|
| Su cubo, otra semilla | 216 de 216 | 216 de 216 |
| Disperso | 4 | 216 de 216 |
| Jerárquico | 0 | 216 de 216 |
| Circular | 4 | 216 de 216 |
| Modular | 212 | 216 de 216 |
| Caótico | 3 | 216 de 216 |

El azar da 4 (216 / 54). A la mañana el examen se corrió con la vara de un tercero: en cada escuela, preguntada sin
dejarla aprender. La noche anterior, con su cubo de lado 48 y sin memoria, pasada ni reparación, el disperso quedó en
90 % al techo de 4.000 rondas y no llegó. La diferencia la hicieron tres ideas del Capitán, del mismo día: la
memoria, reparar en el lugar y la pasada antes de la racha.

### 16.3 Lo que se aprendió de paso

- **Su memoria**: dormida a propósito en la ronda 104, despertó acertando 59 %, lo mismo que sabía cuando se guardó;
  nacida de cero arranca en 15 % ([§11.3](#113-cómo-se-retoma)).
- **Lo que asienta el cubo cuenta**: tras renacer en el circular, acertó de entrada 5 de las primeras 16 señas (la
  primera vez, 0 de 16); el resto lo tuvo que reparar. Los nombres viajan con ella; parte de lo aprendido vivía en la
  pareja con ese cubo.
- **La 24 y la 26 difieren en un cuadrito de 64**, y las distinguió en las seis.
- **Lo nunca visto** (prueba 3): 48 de 48 ([§7.2](#72-una-ronda-de-la-prueba-3)).
- **Memoria de la escuela**: Luma entera con su cubo de 100, 1.073 MB ([§14.2](#142-lo-que-pesan-las-tablas)).

---

## 17. Diferencias entre la v8.61 y el código actual

El examen corrió con el código de la v8.61 ([diff](../razar/datos/avanzada-v8.61.diff)). Lo que cambió después y
toca lo especificado aquí:

| Qué | v8.61 | Código actual | Fuente actual |
|---|---|---|---|
| Lado máximo de su escuela de todos los días | `MU_MAX = 48` | `MU_MAX = 100` (*«el cubo de 100 permanente, que se automodifique»*) | `gen_leer.py:539-541` |
| Una sala nueva de la escuela | Se llenaba entera con ceros | Sólo se escribe lo que no es cero (`FRESH = 2`): el anfitrión da página sólo a lo escrito | `cardumen_cubo.jsm:911-915`, `cardumen_cubo.jsm:474-475` |
| Retomar con otro K | Sólo con el mismo K | Con cualquier K' ≠ 0: lo que entra vuelve a su lugar | `gen_leer.py:10048-10070` |
| Cosas que recorre la pasada | `GJ_K` | `GJ_KN` (K salvo en el modo 5) | `gen_leer.py:10087-10102` |
| Una vuelta sin errores | La pasada seguía hasta `4K` | Termina la pasada (`GJ_LMISS`) | `gen_leer.py:1205-1210`, `gen_leer.py:10881-10883` |
| Racha del modo 5 | — | Una vuelta en un orden de su suerte (`GJ_RST`, `GJ_ROF`) | `gen_leer.py:1211-1217`, `gen_leer.py:10233-10248` |
| Partida cortada en el modo 5 | — | Vuelve a la fase 4 en su misma escuela | `gen_leer.py:9938-9940` |
| Campos `G6`..`G12` (preguntas, charla) | — | Ocupan 0x1B70..0x1EE0 de la sala del juez | `gen_leer.py:1173-1288` |

Ninguna de estas diferencias cambia la ronda del modo 4 en sus escuelas con techo ([§12.4](#124-fase-4-con-techo-juega-como-juega-gjr_free));
en su cubo, la de `GJ_LMISS` puede acortar la primera pasada.

---

## 18. Operación

| Para | Cómo |
|---|---|
| Pedir el examen | Escribir `juego` con las palabras de [§2.2](#22-la-partida-medida) y hacerla renacer. Una partida en curso sigue sola si renace ([§11](#11-una-partida-cortada-sigue-desde-donde-quedó)). |
| Darle las señas sin la lámina | `python razar/cuerpo/senas_huellas.py documentacion/razar/datos/huellas-de-las-senas.txt <casa>` |
| Darle las formas | `python razar/cuerpo/estructuras.py 100 <casa>` (escribe `estructuras` y `razar/cuerpo/estructuras.json`) |
| Verla | `juego` (estado), `juego-rondas` (16 bytes por ronda), `juego-memoria`, y `juego.html` del vigía |
| Pausar sus cambios de código | `codigo-pausa` en su casa con su primera palabra distinta de 0: no pide cambios de su código (leído al nacer, `gen_leer.py:2125-2126`, `gen_leer.py:2242`). Y `codigo.pausa` al lado de la casa: `codigo.sh` la arma como dice su fuente, sin escribir los cambios que se quedó, que siguen en `codigo-mio` (`razar/cuerpo/codigo.sh:33-35`). Se quitan borrando esos archivos. |

Mientras juega, sus jugadas sobre sí misma esperan (`gen_leer.py:2224`) y lo que le dice a él no se le canta a su
escuela (`gen_leer.py:9794`).

---

## 19. Observaciones de verificación

Consecuencias leídas en el código y no observadas en ejecución:

1. **Semilla de la escuela nueva.** `((RNG & 0xFFFF) + 1 + G5_SI) << 24` puede pasar de 16 bits
   ([§12.1](#121-fase-2-pide-una-escuela-nueva-gjf_t1)): con suma ≥ 65.536 el bit 40 se suma al campo de pasos,
   que queda en 4.097 en lugar de 4.096, y la semilla son los 16 bits bajos. Inofensivo; probabilidad de 1 en 65.536
   por escuela.
2. **Notas sin acotar en el registro.** `GJ_NF` ocupa los bits 24..39 de `juego-rondas` sin máscara; una melodía puede
   tener hasta `MU_GSTEPS · lado² = 40.960.000` notas. Con 65.536 o más invadiría los bits 40..42 (en el modo 4, el
   bit 42 dice "en una escuela"). Lo medido llegó a 6.077 notas de media.
3. **`senas` más corto que K señas.** Antes de cada lectura sólo se pone a 0 el primer qword de `G4_BUF`
   ([§6.2](#62-la-huella-de-una-seña)); una lectura que no trae nada deja los otros 56 bytes de la seña anterior.
4. **Una seña de brillo uniforme** da la huella 0: sus tres piezas son la misma, la pieza 0 del piso.
   `senas_huellas.py` rechaza esas huellas; `senas.py` no.
5. **Un `juego-memoria` vacío** creado al abrirlo: `gj_mem` abre con `OPEN_ALWAYS` y lo crea; la lectura
   ([§11.3](#113-cómo-se-retoma)) abre igual y, si lo encuentra vacío, lee K' = 0 y empieza de nuevo.
6. **La regla de reparar no tiene salida si el cubo no suena**: con `GJ_NF = 0` nunca hay acierto
   ([§8.5](#85-lo-que-aprende-y-lo-que-hace-con-el-resultado)), y `GJ_FIX` repite la misma cosa: en una escuela, hasta
   su techo (20.000 rondas; el de la partida no se mira en la fase 4); en su cubo, hasta el techo de la partida. Fue lo
   que pasó con el cubo caótico mudo ([§16.1](#161-resultado)).
7. **`G3_TA` fuera del modo 5.** Si una partida de los modos 1, 2 o 4 se retoma con una memoria de menos cosas
   (`K' < K`), `G3_TA = K'` y `GJ_KN` queda en K ([§11.3](#113-cómo-se-retoma), [§9.4](#94-gj_kn-y-gj_setkn)); la cosa
   de la pasada es `(…) mod K + K'`, que puede ser K o más: fuera de las filas (que tienen K qwords y 64 bytes de
   margen). No ocurrió en el examen (K fijo en 54, `G3_TA = 0`).
8. **`GJ_LMISS` no se guarda.** No está en `juego-memoria` ni en `juego`; al nacer la sala del juez está en ceros. Una
   partida cortada a mitad de una vuelta de la pasada la retoma con 0 errores contados, y esa vuelta puede terminar la
   pasada aunque haya tenido errores antes del corte ([§9.1](#91-la-primera-pasada)).
9. **La sala de paso de la lectura** (`GJ_T5`, `8K' + 64` bytes, `gen_leer.py:10062`) no se devuelve: una vez por vida.

---

## 20. Lo que no está probado

- **Una vida por escuela.** Cada forma se ganó una vez, con su cubo nacido de una semilla. No es un rango (no son
  cinco semillas).
- **Tres renaceres sin causa conocida** en pleno examen (17:15, 18:54, 20:35): su registro se pisa al nacer. Las dos
  últimas vidas duraron unos cien minutos cada una. Se dejó un guardián que guarda el registro anterior; no está en
  este repositorio.
- **Un cubo caótico nació mudo** después de un renacer: cero notas, tres pasos. Con otra semilla cantó y lo ganó. No
  se sabe por qué. La forma es siempre la misma; lo que cambia al renacer son los pesos del cubo, por su semilla. La
  sospecha es que el caótico, con 44.681 piezas sin vecinos ([§13.3](#133-lo-que-miden-las-formas-con-lado-100)), es
  frágil a esos pesos.
- **La regla de reparar no tiene salida si el cubo no suena**: con el cubo mudo quedó repitiendo una seña unas
  2.300 rondas. Es lo primero a arreglar.
- **El cubo no conserva lo que asentó**: tras un renacer, en el circular acertó de entrada 5 de las primeras 16
  señas, contra 0 de 16 la primera vez; el resto lo tuvo que reparar. Cada cambio de forma hace nacer el cubo de
  nuevo. Pendiente: que el mismo cubo vivo cambie de forma, y medir si lo asentado ayuda o estorba.
- **Cada pase tarda 11 a 14 minutos** (15 al renacer). No se midió qué parte es nacer el cubo, conectar sus seis
  millones de vecinos (enviar los dos millones de palabras de la forma: unos 4,3 minutos según
  [§12.2](#122-fase-3-la-escuela-nace-o-se-cablea-gjf_p3-gjf_sh), derivado) o levantarse entera.
- **No se comparó con una tabla simple** jugando el mismo juego, ni se le mostraron señas nunca vistas dentro de una
  forma.
- **Los números de las recetas** (1/2, 1/3, 1/50, 1/16, 0,2..1, 1/20), el techo de 20.000 rondas por escuela, el 37 del
  orden sin aprender y los 4.096 pasos son criterio.
- **El código actual no corrió el examen**: las diferencias de [§17](#17-diferencias-entre-la-v861-y-el-código-actual)
  (la vuelta sin errores, `GJ_KN`, `MU_MAX = 100`, la sala nueva limpia) no se midieron sobre el modo 4.
- Sus cambios a su propio código estaban en pausa desde el 2026-12-10 a la noche (`codigo.pausa`, `codigo-pausa`): uno
  de los que se quedó la hacía caer al nacer. Ninguno se borró.
- No se corrió la batería completa del proyecto. No se compiló instalador.
