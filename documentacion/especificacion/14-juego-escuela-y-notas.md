# 14. El juego de Lewis, la escuela de muñecas rusas y las notas con su largo

Este capítulo especifica el juego de señales de Lewis que Luma juega contra su propia escuela (el bloque `GJ` de
`razar/cuerpo/gen_leer.py`), la escuela misma tal como la ejecuta `razar/cardumen/cardumen_cubo.jsm` (el protocolo de
órdenes 5, 6, 7, 8, 9 y 11, el paso que sólo alimenta por donde pasa la melodía, el aprendizaje y la respuesta de un
bit por nota), las muñecas rusas (`LIM`, la orden 8, la apertura en el juego con `gj_open1` y en la vida diaria con
`mu_pay`), los archivos de la casa [`juego`](#41-juego), [`juego-rondas`](#42-juego-rondas),
[`escuela`](#43-escuela) y [`juego-memoria`](#44-juego-memoria), y las notas con su largo (`r_mus_notes`,
`MU_FRAMES`). Lo construido el 2026-12-10 (versión 8.59) se especifica entero; lo que se agregó al mismo código
después se especifica en la parte que toca al juego y se remite, para su semántica completa, al
[capítulo 15](15-examen-de-las-seis-escuelas.md) (pruebas 3 y 4, formas del cubo con las órdenes 9 y 11, el cubo de
lado 100, la memoria de una partida cortada, la reparación de la racha y la primera pasada; 2026-12-10 a la noche y
2026-12-11) y al [capítulo 16](16-charla-por-el-cubo.md) de esta especificación (la prueba 5 del juego, los diálogos enseñados por tandas a
través del juego con `razar/cuerpo/dialogos_juego.py` y `razar/cuerpo/estudio_dialogos.py`, y la charla contestada
por la escuela, bloques `G7` a `G12`; 2026-12-12 y 2026-12-13; su resumen vigente está en
[el mapa de la charla por el cubo](../razar/mapa-charla-por-el-cubo.md)). No cubre: el idioma Janax
([capítulo 01](01-idioma-janax.md)), los pedidos al núcleo ([capítulo 04](04-nucleo-abi-de-pedidos.md)), el sonido
del núcleo ([capítulo 05, §9](05-nucleo-pantalla-teclado-vigia.md#9-sonido-pedido-44)), las demás escuelas y
voluntades de Razar ([capítulo 07](07-razar-cardumen-canto-hilos.md)), el cuerpo de Luma y su casa en general
([capítulo 08](08-luma-cuerpo-procesos-y-casa.md)), el juicio de sus respuestas por su marco
([capítulo 09, §9.5](09-luma-conversacion-y-respuesta.md#95-balbuceo-y-juicio-de-caminos)), la vista de música y su
habitación ([capítulo 10, §10.7](10-luma-pantalla-lluvia-y-organos-vivos.md#107-vista-de-música-tab)) ni la
automejora ([capítulo 13](13-automejora.md)). Los cambios completos de la versión 8.59:
[`avanzada-v8.59.diff`](../razar/datos/avanzada-v8.59.diff).

---

## 1. Convenciones

### 1.1 Fuentes y citas

- Rigen las convenciones del [capítulo 09, §1.1](09-luma-conversacion-y-respuesta.md#11-fuentes-y-citas).
  `gen_leer.py:N` abrevia `razar/cuerpo/gen_leer.py:N` (13.590 líneas a la fecha de este capítulo);
  `cardumen_cubo.jsm:N` abrevia `razar/cardumen/cardumen_cubo.jsm:N` (1.629 líneas). Toda otra ruta se da completa,
  relativa a la raíz del proyecto.
- Las etiquetas del código emitido se citan por su nombre (`gj_round`, `gjr_w`, ...) con la línea de su `o("...:")`.
  El comportamiento especificado es el del código emitido, no el de los comentarios.
- Los valores numéricos de desplazamientos se obtuvieron evaluando la cabecera del generador
  (`gen_leer.py:1-1360`) sin ejecutar `make()`.
- Un número marcado **criterio** no sale de una medición; uno marcado **medido** lleva su fecha y condiciones.

### 1.2 Registros, salas y accesos

| Elemento | Significado | Fuente |
|---|---|---|
| `jl(r, OFF)` / `js(r, OFF)` | Lectura/escritura del qword `[JZP] + OFF`, la sala del juez. `JZP` es la global `B + 0x1720`; la sala mide `JZ_ROOM` = 8.224 bytes, se crea a cero la primera vez que hace falta (`jz_room`) y no se devuelve. Todos los campos `GJ_*`, `G3_*` ... `G12` viven en ella. | `gen_leer.py:874`, `gen_leer.py:881`, `gen_leer.py:1371-1372`, `gen_leer.py:1465-1468` |
| `dl(r, OFF)` / `ds(r, OFF)` / `da(r, OFF)` | Lectura, escritura y dirección de `DLR + OFF`, la [sala de la palabra](09-luma-conversacion-y-respuesta.md#21-la-sala-de-la-palabra-dlr-32768-bytes). Los campos `MU_*` viven en ella. | capítulo 09, §1.2 |
| `gj_at(reg, FILA, idx)` | `reg` ← dirección de la palabra `idx` de una fila (`[JZP + FILA] + 8·idx`); deja `idx` multiplicado por 8. | `gen_leer.py:9917-9918` |
| `r_mus_say(j1)` | Dice la palabra `j1` a la escuela: [pedido 30](04-nucleo-abi-de-pedidos.md#97-comunicación-entre-cabinas) a la cabina `MU_KID − 1`. | `gen_leer.py:9690-9691` |
| `r_tocar(44, a)` | [Pedido 44](05-nucleo-pantalla-teclado-vigia.md#9-sonido-pedido-44): un mensaje MIDI de tres bytes en los 24 bits bajos de `a`. `0x7BB0` es «todas las notas apagadas» (control 123, canal 1). | `gen_leer.py:9801`, `gen_leer.py:9843` |
| `r_file(38, j11)` | Posicionar; con `j11 = −1` deja en `j13` el tamaño del archivo y el cursor al final (se usa para anexar). | capítulo 09, §1.2 |
| Sala 0 de la escuela | En `cardumen_cubo.jsm` toda variable de estado (`NN`, `LIM`, `AACT`, ...) es un qword de la sala 0 de su cabina, leído con `jld rX, j13, NOMBRE` con `j13 = 0`. Las tablas viven en otra sala cuya dirección se suma a cada puntero al nacer. | `cardumen_cubo.jsm:20-100` |
| `jldi` | Inmediato de 16 bits con extensión de signo: `jldi j3, 0FFFFh` carga −1. El código lo usa como «ninguno» (vecino fuera del borde, pieza que no despertó). | `cardumen_cubo.jsm:827`, `cardumen_cubo.jsm:924` |

### 1.3 Huellas, azar y constantes compartidas

- `GOLD = 0x9E3779B97F4A7C15` (`gen_leer.py:335`): multiplicador de las dispersiones de este capítulo.
- `r_randmod(n)`: el azar de Luma ([capítulo 09, §1.4](09-luma-conversacion-y-respuesta.md#14-deseo-y-azar)).
- Una **pieza** es un entero de 16 bits que indexa la escuela; una **palabra de piezas** lleva tres, en los bits
  0–15, 16–31 y 32–47.
- Una **nota** es un par (paso `t`, pieza de arriba `j`) y se numera `t · n² + j`, con `n` el lado de la escuela y
  `j = x + n·y` ([§6.6](#66-la-respuesta-un-bit-por-nota)).

---

## 2. Qué es

El juego de señales de Lewis con que Razar le ganó a EGG ([`cardumen.md`](../razar/cardumen.md), «El lazo» del
2026-11-03 y «Razar contra una red convencional» del 2026-11-04) lo jugaba una *voluntad* con un dado contra una
*escuela*: un cubo de piezas que canta. Desde la versión 8.59, **la voluntad es Luma** y la otra jugadora es su
propia escuela (`cardumen_cubo.jsm`, su hija, nacida con ella en cada vida). La regla de cada ronda es la de
`razar/cardumen/lazo.pl` con `lee=ritmo` (`gen_leer.py:1024-1034`). Para que llegara hicieron falta cuatro cosas, y
cada una quedó en ella para todo lo que hace:

| Qué | Dónde |
|---|---|
| El juego: nombrar, cantar, leer la melodía, adivinar, aprender | `gen_leer.py`, bloque `GJ` (`:1052`), `gj_frame` (`:10163`), `gj_round` (`:10806`) |
| La escuela alimenta sólo por donde pasa la melodía | `cardumen_cubo.jsm`, `sing` (`:916`), paso `s_step` (`:1028`) |
| La escuela como muñecas rusas: nace grande, abre lo que hace falta | `cardumen_cubo.jsm`, `LIM` (`:64`), orden 8 (`:305`); `gen_leer.py`, `gj_open1` (`:10152`), `mu_pay` (`:9853`) |
| Una nota dura hasta que llega la siguiente | `gen_leer.py`, `MU_FRAMES` (`:507`), `r_mus_notes` (`:9836`) |

Lo que se agregó al juego después, sobre el mismo bloque, y dónde se especifica:

| Fecha | Qué | Dónde |
|---|---|---|
| 2026-12-10 a la noche | Prueba 3 (cosas nunca practicadas), prueba 4 (señas de una lámina), cosa elegida por su suerte, escuela nueva de otra semilla, formas sueltas (orden 9) y su cubo recableado (orden 11), dejarla jugar en cada escuela | [§7.11](#711-la-prueba-3-g3_), [§7.12](#712-lo-que-vino-después); [capítulo 15](15-examen-de-las-seis-escuelas.md) |
| 2026-12-11 | Cubo de lado 100 (`MU_GWAVES`, `MU_GSTEPS`, orden 5 ampliada), memoria de una partida cortada (`juego-memoria`), reparar primero lo que rompió la racha (`GJ_FIX`), primera pasada (`GJ_PASS`) | [§5.2](#52-orden-5-nacer), [§7.3](#73-qué-cosa-toca), [§4.4](#44-juego-memoria); [capítulo 15](15-examen-de-las-seis-escuelas.md) |
| 2026-12-12 y 2026-12-13 | Prueba 5 (preguntas dichas por sus palabras), su escuela contesta la charla (`G7`), contexto (`G8`), lo que él le enseña (`G9`), encadenar (`G10`), preguntas dobles (`G11`), el libro del tema (`G12`), vueltas perfectas al estudiar (`GJ_LMISS`, `GJ_RST`, `GJ_KN`) | [§3.4](#34-la-charla-por-el-cubo-g6-a-g12), [§7.12](#712-lo-que-vino-después); capítulo 16 |

---

## 3. Estructuras en memoria

### 3.1 El bloque `GJ` en la sala del juez

`GJ = PW + 464 = 6.304` dentro de la sala del juez (`gen_leer.py:1018`, `gen_leer.py:1052`); el bloque ocupa hasta
`GJ + 1.600` de los 1.792 bytes que `JZ_ROOM` le reserva (`gen_leer.py:881`). Desplazamientos relativos a `GJ`. Las
catorce primeras palabras (`GJ + 0` a `GJ + 111`, `GJ_SAVE = 112`) son las que se leen y escriben en
[`juego`](#41-juego) (`gen_leer.py:1289`).

| Desp. | Campo | Contenido | Fuente |
|---|---|---|---|
| +0 | `GJ_ON` | Modo: 0 sin juego (o terminado en esta vida), 1 cosas sin nombre, 2 sus formas vivas, 3 prueba 3, 4 señas, 5 preguntas. | `gen_leer.py:1053`, `gen_leer.py:9932`, `gen_leer.py:10928` |
| +8 | `GJ_K` | K, cuántas cosas (1 a 255). | `gen_leer.py:9932` |
| +16 | `GJ_R` | Rondas jugadas. | `gen_leer.py:10837` |
| +24 | `GJ_ST` | Estado de la ronda: 0 nada pendiente, 1 espera la melodía que va a leer, 2 espera la melodía de la canción repetida (no se lee). | `gen_leer.py:10258-10264` |
| +32 | `GJ_M` | La cosa en curso. | `gen_leer.py:10254` |
| +40 | `GJ_HITS` | Aciertos totales. | `gen_leer.py:10880`, `gen_leer.py:10888` |
| +48 | `GJ_STREAK` | Aciertos seguidos de la racha (fuera de la primera pasada). | `gen_leer.py:10888` |
| +56 | `GJ_ARR` | Ronda en que empezó la racha que la hizo llegar (0: todavía no). | `gen_leer.py:10893` |
| +64 | `GJ_MSG` | Canciones enviadas a la escuela. | `gen_leer.py:10293` |
| +72 | `GJ_BEST` | Su última respuesta (la cosa adivinada). | `gen_leer.py:10819-10823` |
| +80 | `GJ_DONE` | 1: la partida terminó. | `gen_leer.py:10915` |
| +88 | `GJ_CEIL` | Techo de rondas (el del banco: 12.000). | `gen_leer.py:10915` |
| +96 | `GJ_N` | Lado de la escuela para esta vida (0: `MU_N` = 5). Lo lee `r_mus_init` desde el archivo. | `gen_leer.py:9675-9676` |
| +104 | `GJ_OPEN` | Lado abierto de la escuela (0 en el archivo: entera; al primer cuadro pasa a valer el lado). | `gen_leer.py:10168-10171` |
| +112 | `GJ_INIT` | 1 cuando `gj_init` ya corrió en esta vida. | `gen_leer.py:9929` |
| +120 | `GJ_READ` | Puntero a la tabla de lo oído ([§3.5](#35-filas-tabla-de-lo-oído-y-lista-de-notas)); 0 hasta que se crea. | `gen_leer.py:10041` |
| +128 | `GJ_FEAT` | Puntero a la lista de notas de la última melodía. | `gen_leer.py:10044` |
| +136 | `GJ_NF` | Notas en esa lista. | `gen_leer.py:10790-10801` |
| +144..+176 | `GJ_T1`..`GJ_T5` | Rasguños. `GJ_T1` y `GJ_T2` son además los 16 bytes que se anexan a `juego-rondas`; `GJ_T4` el acierto de la ronda. | `gen_leer.py:10839-10851` |
| +184 | `GJ_LB` | Etiqueta `juego`. | `gen_leer.py:1471` |
| +192 | `GJ_LB2` | Etiqueta `juego-rondas` (12 bytes: pisa los primeros 4 de `_gj1`, sin uso). | `gen_leer.py:1471` |
| +200 | `_gj1` | Sin uso. | `gen_leer.py:1054` |
| +208 | `GJ_SAY` | Puntero a la fila «cómo la dice»: por cosa, su palabra de tres piezas. | `gen_leer.py:1055` |
| +216 | `GJ_WORD` | Puntero a la fila «con qué la nombró»: modos 1 y 3, el número de su palabra en `palabras`; modos 2, 4 y 5, cuántas veces se la nombró. 0: sin nombre. | `gen_leer.py:10773-10777` |
| +224 | `GJ_HEARD` | Puntero a la fila «cuánto oyó de ella»: notas acumuladas de todas sus melodías aprendidas. | `gen_leer.py:10833` |
| +232 | `GJ_HCAP` | Lugares de la tabla de lo oído (potencia de 2; nace 1.024). | `gen_leer.py:10040` |
| +240 | `GJ_HBITS` | `log2(GJ_HCAP)` (nace 10). | `gen_leer.py:10040` |
| +248 | `GJ_HUSED` | Lugares ocupados. | `gen_leer.py:10127` |
| +256 | `GJ_FCAP` | Capacidad de la lista de notas (nace 1.024). | `gen_leer.py:10040` |
| +264..+288 | `GJ_T6`..`GJ_T9` | Rasguños de `gj_inc` y de `gj_round` (`T7` índice de nota, `T8` suma, `T9` lo oído de la cosa). | `gen_leer.py:10812-10818` |
| +296..+320 | `GJ_G1`..`GJ_G4` | Rasguños de `gj_grow` y `gj_fgrow`. | `gen_leer.py:10133-10145` |
| +328 | | Sin uso. | |
| +336 | `GJ_MISS` | Puntero a la fila «cuántas veces falló» cada cosa desde la última muñeca abierta. | `gen_leer.py:1055`, `gen_leer.py:10910` |

### 3.2 Las pruebas 3 y 4 (`G3`, `G4`)

`G3 = GJ + 344`. Sus diez primeras palabras (`G3 + 0` a `G3 + 79`) son las palabras 14 a 23 de `juego`
(`gen_leer.py:1092-1094`, `gen_leer.py:10985-10988`). Su uso en cada modo se especifica en [§4.1](#41-juego).

| Desp. (de `GJ`) | Campo | Contenido |
|---|---|---|
| +344 | `G3_A` | Modo 3: A, valores del primer rasgo. Modos 1, 2 y 4: ≠ 0, la cosa de cada ronda la elige su suerte. |
| +352 | `G3_B` | Modo 3: B. Modos 1, 2, 4 y 5: cuántas escuelas se preguntan después de llegar. |
| +360 | `G3_H` | Modo 3: H, módulo que esconde cosas. Otros: techo de rondas por escuela si se la deja aprender en ella (0: sólo preguntada). |
| +368 | `G3_PH` | Fase. Modo 3: 0 práctica, 1 preguntada. Otros: 0 su cubo, 2 pide escuela nueva, 3 la escuela nace o se cablea, 4 se juega o se pregunta en ella. |
| +376 | `G3_TR` | Rondas preguntadas en la fase. |
| +384 | `G3_TH` | De ellas, acertadas. |
| +392 | `G3_TA` | Modo 3: aciertos del rasgo a. Modo 5: dónde empiezan las cosas nuevas (la K de su memoria). |
| +400 | `G3_TB` | Modo 3: aciertos del rasgo b. |
| +408 | `G3_KT` | Modo 3: cosas practicadas. Modo 5: P, preguntas nunca practicadas. |
| +416 | `G3_KH` | Modo 3: cosas escondidas. |
| +424..+496 | `G3_THING`, `G3_GA`, `G3_GB`, `G3_LO`, `G3_HI`, `G3_I`, `G3_WA`, `G3_WB`, `G3_OKA`, `G3_OKB` | Estado de una ronda de la prueba 3 ([§7.11](#711-la-prueba-3-g3_)). |
| +504 | `G4_ROW` | Puntero: la huella de 64 bits de cada seña (modo 4) o de cada pregunta (modo 5). |
| +512 | `G4_BUF` | Puntero: 128 bytes para leer una seña. |
| +520 | `G4_LB` | Etiqueta `senas`. |
| +528 | `G4_I` | Índice de lectura de señas. |
| +536 | `PW_PZL` | Etiqueta `codigo-pausa` ([capítulo 13](13-automejora.md)); +552 `PW_PZ`, su primera palabra. |

### 3.3 Escuelas, memoria, racha y pasada (`G5`, `GJ_FIX`, `GJ_PASS`)

`G5 = GJ + 576` (`gen_leer.py:1144-1172`). Semántica en el [capítulo 15](15-examen-de-las-seis-escuelas.md); aquí
sólo lo que el juego lee o escribe.

| Desp. | Campo | Contenido |
|---|---|---|
| +576 | `G5_SI` | Escuela en la que está (0: su cubo nacido de nuevo; 1 en adelante: las formas de `estructuras`). Va al bit 43 de cada ronda. |
| +584 | `G5_NI` | Órganos de entrada de una forma suelta (0: su cubo, sin adaptador). |
| +592 | `G5_BUF` | Puntero a la forma leída de `estructuras`. |
| +600 | `G5_C` | Piezas u órganos de la forma. |
| +608 | `G5_OFF` | Dónde empieza la forma siguiente en `estructuras` (nace 8). |
| +616 | `G5_SH` | Desplazamiento de su suerte para el orden de las preguntas: cosa = `(G3_TR · 37 + G5_SH) mod K`. |
| +624 | `G5_LB` | Etiqueta `estructuras` (11 bytes; pisa `_g5a`, sin uso). |
| +640 | `G5_T` | Palabras de la forma ya enviadas. |
| +648 | `G5_HS` | Cupo de palabras por cuadro (256) y, en `gj_round`, la huella de 20 bits de la melodía. |
| +656 | `G5_RES` | 1: esta vida sigue una partida cortada. |
| +664 | `G5_OFF0` | `G5_OFF` al guardar la memoria. |
| +672 | `G5_MLB` | Etiqueta `juego-memoria` (13 bytes). |
| +688 | `GJ_FIX` | La cosa que se está reparando + 1 (0: ninguna). |
| +696 | `GJ_PASS` | Hasta dónde llegó la primera pasada, de 0 a 4·`GJ_KN`. |
| +704 | `GJ_PST` | Paso de la vuelta, coprimo con `GJ_KN`. |
| +712 | `GJ_POF` | Comienzo de la vuelta. |

### 3.4 La charla por el cubo (`G6` a `G12`)

Bloques agregados el 2026-12-12 y el 2026-12-13 para la prueba 5 y para que la escuela conteste la charla; su
especificación es la del capítulo 16. Ubicación, para completar el mapa de la sala:

| Desp. | Bloque | Contenido (resumen) | Fuente |
|---|---|---|---|
| +720..+736 | `G6_ROW`, `G6_PZ`, `G6_LB` | Preguntas nunca practicadas `{huella, cosa}`; piezas de la que se pregunta; etiqueta `dialogos`. | `gen_leer.py:1182` |
| +752..+992 | `G7` | La escuela contesta: lista (`G7_RDY`), línea de él, respuestas (`G7_ANS`, 16 bytes por cosa), «no sé», sus tres palabras más largas (`G7_S`), lo que se le da a su voz (`G7_CB`, `G7_HINT`). | `gen_leer.py:1194-1204` |
| +1000 | `GJ_LMISS` | Errores en la vuelta en curso de la primera pasada. | `gen_leer.py:1210` |
| +1008, +1016 | `GJ_RST`, `GJ_ROF` | Paso y comienzo de una vuelta de la racha (modo 5). | `gen_leer.py:1217` |
| +1024 | `GJ_KN` | Cuántas cosas recorre la primera pasada. | `gen_leer.py:1223` |
| +1032..+1088 | `G8` | Contexto de cada pregunta (`dialogos-c`). | `gen_leer.py:1231-1232` |
| +1128..+1328 | `G9` | Lo que él le enseña y corrige, su pregunta «¿me enseñás a contestar a eso?», el texto de respuestas que crece. | `gen_leer.py:1241-1267` |
| +1336..+1456 | `G10` | Pasos para encadenar (`pasos`) y la mitad (`mitad`). | `gen_leer.py:1274-1280` |
| +1464..+1520 | `G11` | Preguntas dobles. | `gen_leer.py:1284-1285` |
| +1528..+1592 | `G12`, `G7_QN`, `G7_QS` | El libro del tema; líneas de él contadas. | `gen_leer.py:1286-1288` |

### 3.5 Filas, tabla de lo oído y lista de notas

Todas se piden con [`r_alloc`](04-nucleo-abi-de-pedidos.md#92-memoria-y-cajas) cuando hacen falta
(`gj_rooms`, `gen_leer.py:9965-9970`, `gen_leer.py:10039-10044`) y se agrandan en vez de tener topes fijos.

| Sala | Tamaño | Contenido | Fuente |
|---|---|---|---|
| Filas `GJ_SAY`, `GJ_WORD`, `GJ_HEARD`, `GJ_MISS` | `8K + 64` cada una, las primeras `K` palabras a cero | Una palabra por cosa ([§3.1](#31-el-bloque-gj-en-la-sala-del-juez)). | `gen_leer.py:9967-9970` |
| Tabla de lo oído (`GJ_READ`) | `16 · GJ_HCAP + 64`; nace con 1.024 lugares | Lugares de 16 bytes `{clave, veces}`; clave = `(nota | cosa << 40) + 1` (nunca 0); 0 = lugar vacío. Se duplica al ocuparse la mitad ([§7.8](#78-la-tabla-de-lo-oído-gj_find-gj_inc-gj_grow)). | `gen_leer.py:10040-10043`, `gen_leer.py:10118-10143` |
| Lista de notas (`GJ_FEAT`) | `8 · GJ_FCAP + 64`; nace con 1.024 | Las notas de la última melodía, una por qword. Se duplica cuando `GJ_NF + 64 ≥ GJ_FCAP`. | `gen_leer.py:10044`, `gen_leer.py:10144-10150`, `gen_leer.py:10794` |
| Melodía (`MU_BUF`) | `8 · MU_MWV + 64` | Los bits de la respuesta de la escuela ([§6.6](#66-la-respuesta-un-bit-por-nota)). Del largo de la melodía más larga oída en esta vida: crece si llega una más larga (se devuelve la anterior con el pedido 3). | `gen_leer.py:9776-9780` |

La tabla anterior a la versión 8.59 reservaba un lugar por cada nota posible para cada cosa: con lado 24 y 32 cosas,
520 MB (comentario de `gen_leer.py:1058-1063`). La sala de la melodía era del largo de la más larga que podía
existir: con lado 48, 32 MB (`gen_leer.py:528-529`).

### 3.6 La música en la sala de la palabra (`MU_*`)

`D_MU = 0x7AF8` dentro de `DLR` (`gen_leer.py:498-500`, `gen_leer.py:543-544`, `gen_leer.py:1300`).

| Desp. en `DLR` | Campo | Contenido |
|---|---|---|
| 0x7AF8 | `MU_KID` | Número de cabina de la escuela + 1 (0: no nació). |
| 0x7B00 | `MU_ST` | Estado de la danza: 0 quieta, 1 naciendo, 2 espera cuántos pasos, 3 recibiendo la melodía, 4 tocándola ([§5.1](#51-canal-y-estados-mu_st)). |
| 0x7B08 | `MU_LEFT` | Palabras de la melodía que faltan llegar. |
| 0x7B10 | `MU_STEPS` | Pasos que duró la última canción. |
| 0x7B18 | `MU_BUF` | Puntero a la melodía. |
| 0x7B20 | `MU_W` | Palabras recibidas. |
| 0x7B28 | `MU_T` | Paso que suena (−1 al terminar de llegar). |
| 0x7B30 | `MU_FC` | Cuadros del paso en curso. |
| 0x7B38 | `MU_VIEW` | 1: la vista de música (Tab) está a la vista. |
| 0x7B40 | `MU_DIRTY` | Redibujar. |
| 0x7B48 | `MU_CNT` | Palabras que faltan cantar de lo que ella dijo. |
| 0x7B50 | `MU_N2V` | Lado² de la escuela de esta vida (piezas de una cara). |
| 0x7B58 | `MU_MWV` | Capacidad de `MU_BUF` en palabras. |
| 0x7B60 | `MU_SIDE` | Lado de la escuela de esta vida. |
| 0x7B68 | `MU_TSV` | Puntero a la sala de 256 bytes de [§3.7](#37-la-sala-mu_tsv). |
| 0x7B70 | `MU_HELD` | 1 si en el paso que suena ya empezó una nota (las de antes ya se soltaron). |
| 0x7B78 | `MU_LBL` | Etiqueta `luma/cardumen.bin`. |
| 0x7B98 | `MU_TXT` | 128 bytes: la línea de su núcleo vivo sobre su música. |

### 3.7 La sala `MU_TSV`

256 bytes puestos a cero por `r_mus_init` (`gen_leer.py:9663-9668`); desplazamientos `ME_*` en
`gen_leer.py:542` y descripción en `gen_leer.py:530-533`.

| Desp. | Nombre | Contenido |
|---|---|---|
| +0 | | Las catorce primeras palabras de `juego` tal como se leyeron al nacer (112 bytes). |
| +104 | | Notas que puede tener una melodía: `1 << 40` (sin tope); pisa la palabra 13 leída de `juego`. |
| +112 | | Etiqueta `juego`. |
| +120 | `ME_GAME` | 1: esta vida es de una partida. |
| +128 | `ME_OPEN` | Lado abierto de la escuela de todos los días (primera palabra de `escuela`). |
| +136 | `ME_S` | S, suma de desvíos. |
| +144 | `ME_Q` | Q, suma de cuadrados. |
| +152 | `ME_LS` | Pagadas de su vida. |
| +160 | `ME_LN` | Juzgadas de su vida. |
| +168 | `ME_NP` | Juzgadas vistas en `caminos` la última vez. |
| +176 | `ME_SP` | Pagadas vistas en `caminos` la última vez. |
| +192 | `ME_LBL` | Etiqueta `escuela`. |
| +200, +208 | `ME_C1`, `ME_C2` | Rasguños de `r_mus_notes`: la pieza que suena y su lugar en el cinco por cinco. |
| +216, +224 | `ME_CN`, `ME_CS` | Los dos primeros qwords de `caminos` recién leídos. |
| +232 | `ME_CLB` | Etiqueta `caminos`. |

---

## 4. Archivos de la casa

### 4.1 `juego`

Veinticuatro qwords (192 bytes). Las palabras 0–13 son `GJ + 0..111`; las 14–23, `G3 + 0..79`.

- **Quién lo lee.** `r_mus_init` lee las palabras 0–13 en `MU_TSV` antes de que exista la sala del juez, para saber
  el lado de la escuela (`gen_leer.py:9669-9670`). `gj_init` lee las 24 en `GJ` y `G3` una vez por vida
  (`gen_leer.py:9928-9931`). Un archivo de catorce palabras se lee igual: las diez siguientes quedan en cero.
- **Quién lo escribe.** `gj_save`, al final de cada ronda: posiciona en 0 y escribe 112 + 80 bytes
  (`gen_leer.py:10985-10990`). Al terminar, guarda primero y recién después pone `GJ_ON` en 0 en memoria
  (`gen_leer.py:10927-10928`, `gen_leer.py:11041`): el archivo conserva el modo con `GJ_DONE = 1`.
- **Para pedir una partida** se escriben el modo, K, el techo y, si se quiere, el lado y la muñeca de partida, con
  las demás palabras en cero; la partida empieza al renacer.

| # | Campo | Escribe quien pide | Se actualiza |
|---|---|---|---|
| 0 | `GJ_ON`, modo | 1, 2, 3, 4 ó 5 | — |
| 1 | `GJ_K` | K, de 1 a 255 (la ronda guarda la cosa en ocho bits) | — |
| 2 | `GJ_R`, ronda | 0 | cada ronda |
| 3 | `GJ_ST` | 0 | cada ronda |
| 4 | `GJ_M`, cosa en curso | 0 | cada ronda |
| 5 | `GJ_HITS`, aciertos | 0 | cada acierto |
| 6 | `GJ_STREAK`, seguidos | 0 | cada ronda |
| 7 | `GJ_ARR`, ronda en que llegó | 0 | al llegar |
| 8 | `GJ_MSG`, canciones | 0 | cada canción |
| 9 | `GJ_BEST`, su última respuesta | 0 | cada ronda |
| 10 | `GJ_DONE` | 0 | al terminar |
| 11 | `GJ_CEIL`, techo de rondas | 12.000 (el del banco); no 0 ([§13](#13-observaciones-de-verificación)) | — |
| 12 | `GJ_N`, lado de la escuela | 0 = 5 (`MU_N`) | — |
| 13 | `GJ_OPEN`, lado abierto | 0 = entera | al abrir una muñeca |
| 14 | `G3_A` | modo 3: A; otros: ≠ 0 cosa por suerte | — |
| 15 | `G3_B` | modo 3: B; otros: escuelas después de llegar | — |
| 16 | `G3_H` | modo 3: H; otros: techo por escuela si aprende en ella | — |
| 17 | `G3_PH`, fase | 0 | al cambiar de fase |
| 18 | `G3_TR`, preguntadas | 0 | — |
| 19 | `G3_TH`, acertadas | 0 | — |
| 20 | `G3_TA` | 0 | modo 3: aciertos de a; modo 5: comienzo de lo nuevo |
| 21 | `G3_TB` | 0 | modo 3: aciertos de b |
| 22 | `G3_KT` | modo 5: P | modo 3: practicadas (lo calcula `gj_init`) |
| 23 | `G3_KH` | 0 | modo 3: escondidas |

### 4.2 `juego-rondas`

Dieciséis bytes por ronda, anexados (posicionar con −1 y escribir `GJ_T1`, `GJ_T2`). Si el archivo no se puede
abrir, la ronda no se anota y el juego sigue (`gen_leer.py:10850-10851`, `gen_leer.py:11010-11011`).

**Ronda de `gj_round` (modos 1, 2, 4 y 5)**, `gen_leer.py:10838-10849`:

| Palabra | Bits | Contenido |
|---|---|---|
| 1 | 0–7 | La cosa (`GJ_M`). |
| 1 | 8–15 | Su respuesta (`GJ_BEST`). |
| 1 | 16 | Acertó: respuesta = cosa y oyó al menos una nota. |
| 1 | 24– | Notas oídas (`GJ_NF`); el campo no tiene ancho propio ([§13](#13-observaciones-de-verificación)). |
| 1 | 42 | `G3_PH >> 2`: 1 en la fase 4 (escuela nueva, o pregunta nunca practicada). |
| 1 | 43– | `G5_SI`, la escuela. |
| 1 | 50 | Ronda de la primera pasada. |
| 2 | 0–19 | `GJ_WORD` de la cosa, 20 bits. |
| 2 | 20–39 | Huella de la melodía: `h = XOR (nota + 1)·GOLD` sobre sus notas; se guardan los bits 44–63 de `h`. |
| 2 | 40–55 | Pasos que duró la melodía (`MU_STEPS`). |
| 2 | 56–63 | Lado abierto (`GJ_OPEN`). |

**Ronda de `g3_round` (modo 3)**, `gen_leer.py:11003-11009`:

| Palabra | Bits | Contenido |
|---|---|---|
| 1 | 0–7 | La cosa (`G3_THING`). |
| 1 | 8–15 | Su respuesta como cosa: `GA · B + GB − A`; 255 si alguno de los dos rasgos no tuvo respuesta. |
| 1 | 16 | Acertó los dos rasgos. |
| 1 | 24– | Notas oídas. |
| 1 | 40, 41 | Acertó el rasgo a; acertó el rasgo b. |
| 1 | 42 | Fase (0 práctica, 1 preguntada). |
| 2 | 0–39 | `GJ_WORD` de la palabra del rasgo a, sin máscara. |
| 2 | 40–55 | Pasos. |
| 2 | 56–63 | Lado abierto. |

### 4.3 `escuela`

56 bytes, el estado de la escuela de todos los días. Lo lee `r_mus_init` en `MU_TSV + 128`
(`gen_leer.py:9672-9673`) y lo reescribe `mu_pay` desde la posición 0 cada vez que mira el pago
(`gen_leer.py:9878-9880`). En una vida de partida no se escribe.

| Desp. | Contenido |
|---|---|
| +0 | Lado abierto (0 o ausente: `MU_N` = 5). |
| +8 | S. |
| +16 | Q. |
| +24 | Pagadas de su vida. |
| +32 | Juzgadas de su vida. |
| +40 | Juzgadas vistas en `caminos`. |
| +48 | Pagadas vistas en `caminos`. |

### 4.4 `juego-memoria`

Lo escribe `gj_mem` (`gen_leer.py:10106-10116`) desde la posición 0, al final de cada vuelta de K rondas mientras
aprende (`gen_leer.py:10917`), antes de pedir cada escuela nueva (`gen_leer.py:10177`) y al llegar en el modo 5
(`gen_leer.py:10896`, `gen_leer.py:10899`). Su semántica (seguir una partida cortada; un repertorio que crece) está en
el [capítulo 15](15-examen-de-las-seis-escuelas.md) y en el capítulo 16.

| Bytes | Contenido |
|---|---|
| 8 | K. |
| 24 | `GJ_HCAP`, `GJ_HBITS`, `GJ_HUSED`. |
| 8 | `G5_SI`. |
| 8 | `G5_OFF0`. |
| 4 × 8K | Las filas `GJ_SAY`, `GJ_WORD`, `GJ_HEARD`, `GJ_MISS`, en ese orden. |
| 16 × `GJ_HCAP` | La tabla de lo oído, entera. |
| 24 | `GJ_PASS`, `GJ_PST`, `GJ_POF`. |

Al leerla (`gen_leer.py:10045-10086`), sólo si `G5_RES = 1`: si el archivo no se abre o su K guardado es 0, la
partida empieza de nuevo (`gro_bad`: ronda, aciertos, racha, llegada, canciones, fase, `G3_TH`, escuela, `G5_OFF`,
`G5_RES` y pasada a 0). Si no, la tabla vieja se devuelve (pedido 3), se leen `GJ_HCAP`, `GJ_HBITS`, `GJ_HUSED`,
`G5_SI` y `G5_OFF0` (que pasa a `G5_OFF`), cada fila se lee entera con el K guardado y se copian
`min(K guardado, K)` palabras a su lugar, la tabla se lee entera en una sala nueva de `16 · GJ_HCAP + 64` bytes y
luego la pasada. Si el K guardado es menor que el de `juego`, el juego marca un repertorio que creció, **en cualquier
modo**: borra pasada, racha, llegada, fase, `G3_TR`, `G3_TH` y reparación y pone `G3_TA` = K guardado, de modo que
en el modo 5 la primera pasada recorra sólo lo nuevo (`gj_setkn`, `gen_leer.py:10087-10094`; para los otros modos,
[§13](#13-observaciones-de-verificación)).

### 4.5 Otros archivos que lee el juego

| Archivo | Para qué | Fuente |
|---|---|---|
| [`palabras`](08-luma-cuerpo-procesos-y-casa.md#8819-armonia-acorde-palabras-v751) | Modo 1: 16 bytes por palabra suya; la huella del nombre es el XOR de sus dos qwords. | `gen_leer.py:10753-10759` |
| `palabras-cuenta` | Modo 1: la cuenta de cada palabra `{bits ahorrados, trabajo}` para elegir entre dos. | `gen_leer.py:1665-1671` |
| `senas` | Modo 4: K señas de 64 bytes (brillo 8 × 8). | `gen_leer.py:10020-10038` |
| `estructuras` | Escuelas de otras formas ([capítulo 15](15-examen-de-las-seis-escuelas.md)). | `gen_leer.py:10183-10207` |
| `dialogos`, `dialogos-r`, `dialogos-c`, `pasos`, `mitad` | Modo 5 y charla por el cubo (capítulo 16). | `gen_leer.py:9971-10019` |
| [`caminos`](08-luma-cuerpo-procesos-y-casa.md#874-caminos-dos-escritores) | `mu_pay`: sus dos primeros qwords. | `gen_leer.py:9855-9856` |

---

## 5. El protocolo con la escuela

### 5.1 Canal y estados (`MU_ST`)

La escuela es la cabina `luma/cardumen.bin`, lanzada por el cuerpo en `r_mus_init` con derechos de memoria
(`gen_leer.py:9654-9660`; la tabla de procesos del [capítulo 08](08-luma-cuerpo-procesos-y-casa.md)). La pensadora no
tiene escuela (`PENS`, `gen_leer.py:9656`). Madre e hija se hablan en palabras de 64 bits: la madre con el
[pedido 30](04-nucleo-abi-de-pedidos.md#97-comunicación-entre-cabinas) (`r_mus_say`); la hija lee su buzón con el
pedido 31 y, si está vacío, duerme en el pedido 29 sin costo (`hear`, `cardumen_cubo.jsm:1590-1610`); termina sola si
nadie queda que pueda saludarla. Las palabras que vuelven las recibe `r_mus_word` (`gen_leer.py:9767-9791`) según
`MU_ST`:

| `MU_ST` | Qué espera | Qué hace con la palabra |
|---|---|---|
| 1 naciendo | Bytes que necesita su sala (0: le alcanza la que tiene). | Si no es 0: pide la sala (pedido 2), se la pasa a la hija (pedido 23) y le dice 0 para que la tome. Luego, en una vida que no es de partida, le manda la orden 8 con `ME_OPEN`. `MU_ST ← 0`. |
| 2 | Pasos que duró la canción. | `MU_STEPS`; `MU_LEFT ← ⌈pasos · lado² / 64⌉`; agranda `MU_BUF` si hace falta; `MU_W ← 0`; `MU_ST ← 3` (o directo a 4 si no hay palabras). |
| 3 | Las palabras de la melodía. | Las guarda en orden; al llegar la última, `MU_T ← −1`, `MU_FC ← 0`, `MU_ST ← 4`. |
| 4 | Nada: la melodía se toca, un paso por cuadro ([§9](#9-las-notas-con-su-largo)). | Al pasar `MU_T` el último paso, `MU_ST ← 0` (`gen_leer.py:11053`). |

### 5.2 Orden 5: nacer

Una palabra (`cardumen_cubo.jsm:5-8`, `cardumen_cubo.jsm:338-386`):

| Bits | Contenido |
|---|---|
| 0–7 | 5. |
| 8 | 1: callada, nunca aprende. |
| 9 | 1: cada pieza conserva el total que dice a sus vecinas (`conserve`). |
| 10–15 | Saludos (olas) que puede tener una canción; 0 = 256. |
| 16–23 | Lado `n`. |
| 24–39 | Semilla (16 bits). |
| 40–55 | Pasos que puede durar una canción; 0 = `256 + n³`. |

La hija responde con los bytes que necesita su sala de tablas, o 0 si la que ya tiene alcanza; en el primer caso
espera una palabra de la madre y toma la sala con el pedido 25 (`cardumen_cubo.jsm:453-475`). Nace entera
(`LIM ← n`, `cardumen_cubo.jsm:451-452`).

La madre arma la orden 5 en `r_mus_init` (`gen_leer.py:9686-9687`) como
`(RNG & FFFFh) << 24 | MU_SIDE << 16 | 5`, más, sólo en una vida de partida (`ME_GAME = 1`), lo que agrega `mu_gx`:
`MU_GWAVES << 10 | MU_GSTEPS << 40`, 4 olas y 4.096 pasos (`gen_leer.py:538`, `gen_leer.py:9849-9851`). Ambos son
criterio: una cosa es una o dos palabras, de ahí cuatro olas; y con lado 48 las melodías duraban unos cien pasos,
según el comentario de `gen_leer.py:534-537` ([capítulo 15](15-examen-de-las-seis-escuelas.md)). Nunca manda los bits 8 ni 9: su escuela aprende y no conserva
totales. Una escuela nueva del juego usa la semilla `(RNG & FFFFh) + 1 + G5_SI` (`gen_leer.py:10178`).

### 5.3 Orden 6: una canción

Una palabra de cabecera y una palabra de piezas por saludo (`cardumen_cubo.jsm:9-13`, `cardumen_cubo.jsm:138-170`):

| Bits | Contenido |
|---|---|
| 0–7 | 6. |
| 8–15 | Saludos (a lo sumo 255). |
| 16 | 1: sólo se oye; la escuela no aprende de ella. |

Cada saludo siguiente es una palabra con tres piezas en los bits 0–15, 16–31, 32–47. Si llegan más saludos que
`WCAP`, se canta con los primeros `WCAP` (`cardumen_cubo.jsm:160-167`). La hija canta ([§6.3](#63-una-canción-limpieza-y-saludos)),
contesta ([§6.6](#66-la-respuesta-un-bit-por-nota)) y aprende ([§6.5](#65-aprendizaje)).

### 5.4 Orden 8: abrir una muñeca

`(lado << 16) | 8`: `LIM ← lado`, acotado a `[2, n]` (`c_open`, `cardumen_cubo.jsm:305-322`). No contesta. Nada
vuelve a nacer: pesos, tasas y lo aprendido quedan.

### 5.5 Órdenes 7, 9, 11 y fin

- **7, cómo está** (`how`, `cardumen_cubo.jsm:752-815`): contesta dos palabras, las piezas cuyo total difiere del de
  nacimiento y `(pesos en 255) << 32 | pesos existentes`.
- **9, una forma suelta** y **11, su cubo recableado**: [capítulo 15](15-examen-de-las-seis-escuelas.md)
  (`cardumen_cubo.jsm:68-77`, `cardumen_cubo.jsm:175-304`).
- **Cualquier otra orden** (el encabezado documenta la 3): contesta su huella
  (`h = (31h + v) mod 2^48` sobre pesos y tasas) y termina (`cardumen_cubo.jsm:326-330`, `cardumen_cubo.jsm:1550-1574`).

### 5.6 Quién manda cada orden

| Orden | Rutina de la madre | Cuándo | Fuente |
|---|---|---|---|
| 5 | `r_mus_init` | Al nacer el cuerpo (`gen_leer.py:12284`). | `gen_leer.py:9686` |
| 5 | `gj_frame` (`gjf_t1`) | Fase 2: escuela nueva de otra semilla. | `gen_leer.py:10176-10179` |
| 8 | `r_mus_word` (`mw_ready`) | Recién nacida, si la vida no es de partida: abre a `ME_OPEN`. | `gen_leer.py:9771-9772` |
| 8 | `gj_frame` (`gjf_o`) | Primer cuadro de la partida si `GJ_OPEN ≠ 0`. | `gen_leer.py:10170-10171` |
| 8 | `gj_frame` (`gjf_p3`) | Fase 3 en su cubo nacido de nuevo: vuelve a `GJ_OPEN`. | `gen_leer.py:10181-10182` |
| 8 | `gj_open1` | Una cosa falló cuatro veces. | `gen_leer.py:10154` |
| 8 | `mu_pay` | Veredicto de que sus respuestas pagan menos que su vida. | `gen_leer.py:9872-9873` |
| 6 | `r_mus_sing` | Lo que ella dice ([§8.2](#82-lo-que-dice-cantado-r_mus_sing)). | `gen_leer.py:9807` |
| 6 | `gj_sing`, `g3_sing` | Cada canción del juego. | `gen_leer.py:10276-10291`, `gen_leer.py:10950-10954` |
| 9, 11 | `gj_frame` (`gjf_sh`) | Escuelas de otras formas. | `gen_leer.py:10193-10203` |

Antes de mandar una canción mientras otra suena (`MU_ST = 4`), la madre apaga todas las notas (`0x7BB0`,
`gen_leer.py:9799-9801`, `gen_leer.py:10269`).

---

## 6. La escuela por dentro (`cardumen_cubo.jsm`)

### 6.1 Al nacer

`born` (`cardumen_cubo.jsm:338-629`):

1. Lee la orden ([§5.2](#52-orden-5-nacer)): `WHISP`, `CONS`, `NN = n`, `N2 = n²`, `PP = n³`, `SINK = n³ − n²`,
   `TMAX = 256 + n³` (o los pasos dados), `WCAP` (o 256), `SEEDV`.
2. Asigna lugar a cada tabla en su sala, en este orden (`cardumen_cubo.jsm:387-447`): `AW` (8 bytes por pieza: seis
   pesos, dos sin uso), `ARATE` (1), `AFT` (8: paso en que despertó en esta canción, −1 si no), `ANB` (48: seis
   vecinos), `AINP` (8: lo que se le dijo en el paso), `AMASK` (1: de qué lados la empujaron), `ANCNT` (1: cuántos
   vecinos tiene), `AORP` (1: alguna ola la empujó), `AUNI` (1: despierta en alguna ola), `ANOW`, `AWOKE`, `APUSH`
   (`WCAP` bytes por pieza cada una: por ola, despierta ahora, despertó alguna vez, la empujó en este paso), `ATOP`
   (`⌈TMAX · n² / 64⌉` qwords: la cara de arriba de cada paso), `ABORN` (8: total que dice al nacer), cuatro listas de
   un qword por pieza (`AACT`, `ANEXT`, `ATOUCH`, `AWOKL`) y dos bytes por pieza (`ASHELL`, `AZ`). Las tablas de un
   byte por pieza se redondean a múltiplo de 8.
3. Vecinos en el orden +x, −x, +y, −y, +z, −z; −1 fuera del borde (`cardumen_cubo.jsm:513-561`). La pieza `i` está en
   `x = i mod n`, `y = (i / n) mod n`, `z = i / n²`.
4. Su muñeca: `ASHELL[i] = max(x, y, z)`; su capa: `AZ[i] = z` (`cardumen_cubo.jsm:562-576`).
5. Pesos y tasas de la semilla: `s ← (s · 1103515245 + 12345) mod 2^31` en orden, peso = `(s >> 16) mod 256`; tasa 20
   (`cardumen_cubo.jsm:582-614`); `ABORN` de cada pieza (`cardumen_cubo.jsm:615-628`).

Tamaño de la sala, calculado de estas fórmulas (no medido): lado 5 con 256 olas, 114.392 bytes; lado 48 con 256 olas
y canción sin tope, 130.019.328; lado 100 con 256 olas y canción sin tope, 2.137.320.000 (≈ 2,1 GB, la cifra que el
[capítulo 15](15-examen-de-las-seis-escuelas.md) da para antes de la orden 5 ampliada); lado 100 con 4 olas y 4.096
pasos (la escuela de una partida), 136.120.000.

### 6.2 Una sala nueva está limpia

`FRESH` (`cardumen_cubo.jsm:55`, `cardumen_cubo.jsm:911-978`): 0 la sala es la de antes y hay que llenar las tablas
enteras en la primera canción; 2 la sala es nueva; 1 ya está. Toda sala que el motor crea es memoria nueva en cero y el
anfitrión le da página sólo cuando se escribe (comentario de `cardumen_cubo.jsm:911-915`, que cita
`ambientes.inc`, `box_new`). Por eso, con `FRESH = 2`, la primera canción sólo escribe lo que no es cero (`AFT ← −1`)
y no recorre el resto. Antes llenar con ceros escribía todo: un cubo de lado 100 con sus 256 olas y su canción más
larga escribía unos 2 GB que ninguna canción toca mientras su muñeca es chica.

### 6.3 Una canción: limpieza y saludos

1. **Limpieza parcial** (`sg_part`, `cardumen_cubo.jsm:979-1015`): de la canción anterior sólo se limpian las piezas
   que despertaron en ella (`AWOKL`, `WOKN`): `AFT ← −1`, `AUNI ← 0` y, en cada una de sus `PSLEN` olas,
   `ANOW ← 0`, `AWOKE ← 0`.
2. Se limpian las `PTOPW` palabras de `ATOP` que ocupó la respuesta anterior; `WOKN = ACTN = TCUR = 0`;
   `PSLEN ← SLEN` (`cardumen_cubo.jsm:1016-1027`).
3. **Saludo** (`press`, `cardumen_cubo.jsm:855-907`): si `TCUR < SLEN`, el saludo `TCUR` empieza su ola: sus tres
   piezas quedan despiertas y despertadas en esa ola (`ANOW`, `AWOKE`) y, si no lo estaban en ninguna, entran a
   `AACT` (`AUNI ← 1`). Un saludo por paso: el saludo `w` es la ola `w`.

### 6.4 Un paso: sólo por donde pasa la melodía

Antes, cada paso recorría las `n³` piezas ocho veces, estuviera quien estuviera despierto. Una ola sólo pasa de una
pieza a sus vecinas, así que un paso sólo puede cambiar las piezas despiertas y las que ellas empujan; esas dos listas
(`AACT` y `ATOUCH`) son todo lo que mira (`cardumen_cubo.jsm:42-56`). `s_step` (`cardumen_cubo.jsm:1028-1401`):

1. **Fin.** Si nadie está despierto (`ACTN = 0`) y no quedan saludos (`TCUR ≥ SLEN − 1`), termina la canción. Si
   `TCUR ≥ TMAX`, también: una canción más larga que su sala se corta ahí (`cardumen_cubo.jsm:1029-1047`).
2. **Cara de arriba.** La capa que contesta es `z = LIM − 1`. Para cada pieza `p` de `AACT`: si `AZ[p] = LIM − 1`,
   pone el bit `TCUR · n² + (p − (LIM − 1) · n²)` de `ATOP`; si `AFT[p] = −1`, `AFT[p] ← TCUR` y `p` entra a `AWOKL`
   (`cardumen_cubo.jsm:1048-1104`).
3. **Empujes** (`sx_w` .. `sx_d`, `cardumen_cubo.jsm:1105-1216`). Para cada ola `w < SLEN` y cada `p` de `AACT`
   despierta en esa ola que no esté en la cara de arriba (la cara de arriba no empuja), para cada dirección `d`, con
   `q` su vecino: se salta si `q` está fuera del borde, si **`ASHELL[q] ≥ LIM` (muñeca cerrada)**, o si `q` ya
   despertó en esa ola. Si no: `AINP[q] += AW[p][d]`; `AMASK[q] |= 1 << (d XOR 1)` (el lado desde el que la empujan);
   `APUSH[w][q] ← 1`; y si es la primera vez en el paso (`AORP[q] = 0`), `q` entra a `ATOUCH`.
4. Las de `AACT` dejan de estar despiertas (`AUNI ← 0`, `cardumen_cubo.jsm:1217-1231`).
5. **Quién despierta** (`cardumen_cubo.jsm:1232-1299`). Cada `q` de `ATOUCH` despierta si `AINP[q] ≥ 100` (lo que
   le dijeron todas las olas sumado) **y** está en armonía: `2 · (vecinos que la empujaron) ≤ (vecinos en la muñeca
   abierta)`. Los vecinos de una muñeca cerrada no cuentan.
6. **Por ola** (`cardumen_cubo.jsm:1300-1354`): las que estaban despiertas en la ola dejan de estarlo; cada `q`
   tocada queda despierta en la ola `w` si la ola la empujó y despertó (`APUSH & AUNI`), y lo suma a `AWOKE[w][q]`;
   `APUSH` se limpia.
7. **Lista siguiente** (`cardumen_cubo.jsm:1355-1401`): las tocadas que despertaron forman `ANEXT`; a todas las
   tocadas se les limpia `AINP`, `AMASK`, `AORP`; `AACT` y `ANEXT` cambian de lugar; `TCUR += 1`; `press`; otro paso.

El 100 y la regla de la mitad son del motor de Razar, heredados ([`cardumen.md`](../razar/cardumen.md)); este
capítulo no los midió.

### 6.5 Aprendizaje

Al terminar la canción (`s_done`, `cardumen_cubo.jsm:1403-1518`), salvo con `WHISP` o con una canción que sólo se oye
(`SQ`, bit 16 de la orden 6): **aprenden sólo las piezas que despertaron en esta canción** (`AWOKL`, en su orden).
Para cada una, `p`, y cada vecino `q` abierto:

- si `q` no despertó (`AFT[q] < 0`): `AW[p][d] −= 1`, hasta 0;
- si despertaron juntas, `(AFT[q] − AFT[p])² ≤ 1`: `AW[p][d] += ARATE[p]`, hasta 255;
- si no, nada.

Luego `ARATE[p] −= 1`, hasta 1, y, si nació con `CONS`, conserva su total (`conserve`, `cardumen_cubo.jsm:668-750`).
Nada se aprende hacia una pieza cerrada.

### 6.6 La respuesta: un bit por nota

`answer` (`cardumen_cubo.jsm:1520-1548`): una palabra con los pasos que duró (`TCUR`) y después
`⌈TCUR · n² / 64⌉` palabras con los bits de `ATOP`: el paso `t`, la pieza de arriba `j = x + n · y`, en el bit
`t · n² + j`. `PTOPW` guarda cuántas palabras ocupó, para limpiarlas en la canción siguiente. `n` es el lado entero,
no el de la muñeca abierta: un mismo `(x, y)` es la misma nota cuando se abre otra muñeca, aunque la capa que contesta
sea otra.

Las respuestas pasaron de un byte a un bit por nota en la versión 8.59: con lado 48 la tabla de bytes pedía 255 MB.

### 6.7 Muñecas rusas

La escuela nace del lado más grande y sólo está abierto un cubo interior: las piezas con `x`, `y` y `z` menores que
`LIM` (`cardumen_cubo.jsm:57-66`). Consecuencias, cada una en el código:

- Las muñecas comparten el piso (`z = 0`) y la esquina de origen, así que una cosa se dice en el mismo lugar cuando
  se abre una más ([§7.4](#74-nombrar-gj_name-gj_piezas)).
- La cara que contesta es la capa `z = LIM − 1` ([§6.4](#64-un-paso-sólo-por-donde-pasa-la-melodía), paso 2).
- Una pieza cerrada es como una fuera del borde: nadie le dice nada (`sx_d`, `cardumen_cubo.jsm:1149-1156`), nadie la
  cuenta como vecina en la armonía (`cardumen_cubo.jsm:1265-1279`), nada se aprende hacia ella
  (`cardumen_cubo.jsm:1453-1461`).
- **Orden 8** abre al lado de sus bits 16–23. Nada vuelve a nacer; lo que aprendió el cubo interior queda.
- Nacida, está entera (`LIM = n`): la escuela de siempre.
- La escuela no se cierra: no hay orden que baje `LIM` salvo la 8 con un lado menor, y la madre nunca la manda así.

### 6.8 Que sigue siendo la misma escuela

Medido el 2026-12-10 (versión 8.59): seis partidas de la voluntad de los acertijos con la escuela de antes y la de
ahora, lados 4, 5, 7 y 12, aprendiendo y callada, dan la misma huella de respuestas y la misma huella de todos los
pesos; y `razar/cardumen/conserva_prueba.sh` pasa. El cambio de la escuela es de costo, no de comportamiento. Las
voluntades que la usan están en el [capítulo 07, §5.7](07-razar-cardumen-canto-hilos.md#57-voluntad_juegojsm-y-voluntad_acertijosjsm).

---

## 7. El juego (`GJ`)

### 7.1 Inicio (`gj_init`, `gj_rooms`)

`gj_init` (`gen_leer.py:9928-9964`) corre una vez por vida, en el cuerpo (no en la pensadora), llamada desde
`gj_frame` y desde `pb_pre` (`gen_leer.py:2224`):

1. `GJ_INIT ← 1`; lee `juego` ([§4.1](#41-juego)). Sin archivo: `GJ_ON ← 0`.
2. Si `GJ_DONE ≠ 0`, `GJ_ON = 0`, `K = 0` o `K ≥ 256`: `GJ_ON ← 0` (no hay partida).
3. `G5_RES ← 0`, `GJ_FIX ← 0`. Si `GJ_R = 0` o el modo es 3: partida nueva (`gji_new`), con todos los contadores,
   fases, escuelas y pasada en 0.
4. Si no, **sigue una partida cortada** (`G5_RES ← 1`): borra lo de la ronda en curso (`GJ_ST`, `GJ_M`, `GJ_BEST`,
   `G3_TR`, `G5_NI`, `G5_BUF`) y, si estaba en una escuela (`G3_PH ≠ 0`), vuelve a pedirla (`G3_PH ← 2`; en el modo 5,
   `G3_PH ← 4`, preguntar de nuevo desde la primera), con `G3_TH` y `G6_PZ` a 0. Una escuela en la que estaba se
   empieza de nuevo.
5. **Modo 3** (`gen_leer.py:9945-9958`): pone a 0 fase, contadores e índice y cuenta las cosas practicadas (`G3_KT`)
   y escondidas (`G3_KH`): la cosa `m` tiene `a = m / B`, `b = m mod B` y está escondida si `H ≠ 0` y
   `(a + b) mod H = 0`. Con `B = 0` o sin practicadas: no hay partida (`GJ_ON ← 0`).

`gj_rooms` (`gen_leer.py:9965-10086`) corre en el primer cuadro con la escuela quieta: crea las cuatro filas, las
salas de los modos 4 y 5 y la tabla de lo oído ([§3.5](#35-filas-tabla-de-lo-oído-y-lista-de-notas)); si
`G5_RES = 1`, carga `juego-memoria` ([§4.4](#44-juego-memoria)). Termina con `gj_setkn`: `GJ_KN = K − G3_TA` en el modo
5 si es positivo; si no, `K` (y, en el modo 5, `G3_TA ← 0`: la pasada recorre todas desde la primera). En los demás
modos `GJ_KN = K`.

**Modo 4, la huella de una seña** (`gen_leer.py:10026-10036`): con `Σ` la suma de sus 64 brillos, el bit `i` vale 1
si `64 · v_i > Σ` (más clara que su propio brillo medio, un umbral suyo y no de este archivo).

### 7.2 El cuadro (`gj_frame`)

`r_mus_frame` llama a `gj_frame` en cada cuadro del cuerpo (`gen_leer.py:11047`). Si la escuela no nació
(`MU_KID = 0`) o no hay partida, vuelve. Si no (`gen_leer.py:10163-10266`):

| `GJ_ST` | `MU_ST` | Acción |
|---|---|---|
| 0 | 0 ó 4 | Primer cuadro: `gj_rooms` y la muñeca de partida ([§5.6](#56-quién-manda-cada-orden)). Luego, según el modo y la fase: modo 3, `g3_go`; fase 2, escuela nueva; fase 3, nace o se cablea; si no, elige la cosa ([§7.3](#73-qué-cosa-toca)), la nombra si no tiene nombre ([§7.4](#74-nombrar-gj_name-gj_piezas)), la canta ([§7.5](#75-cantar-gj_sing)) y `GJ_ST ← 1`. |
| 0 | 1, 2, 3 | Espera. |
| 1 | 4 | La melodía llegó entera: `gj_round` (modo 3: `g3_round`). |
| 2 | 4 | Llegó la canción repetida: no se lee; `GJ_ST ← 0`. |
| 1, 2 | ≠ 4 | Espera. |

El juego no espera a que la melodía termine de sonar: con `MU_ST = 4` ya manda la siguiente, y la madre apaga las
notas al mandarla.

Las fases de escuela nueva dentro de ese mismo cuadro (`gen_leer.py:10175-10207`):

- **Fase 2** (`gjf_t1`): guarda su memoria (`G5_OFF0 ← G5_OFF`, `gj_mem`), manda la orden 5 de una escuela nueva
  ([§5.2](#52-orden-5-nacer)), `MU_ST ← 1`, `G3_PH ← 3`, pone a 0 `G3_TR`, `GJ_STREAK`, `GJ_PASS`, `GJ_PST` y
  `GJ_FIX`, y `G5_SH ← r_randmod(K)`. No canta en ese cuadro.
- **Fase 3** (`gjf_p3`), cuando la escuela ya nació: en su cubo (`G5_SI = 0`), `G3_PH ← 4`, `G5_NI ← 0`, orden 8 a
  `GJ_OPEN`, y en el mismo cuadro elige la cosa y canta. En una forma (`G5_SI ≥ 1`, `gjf_sh`): lee la forma de
  `estructuras` y se la manda con las órdenes 9 u 11, 256 palabras por cuadro; al terminar (o si el archivo no se
  abre), `G3_PH ← 4` ([capítulo 15](15-examen-de-las-seis-escuelas.md)).

### 7.3 Qué cosa toca

En orden de prioridad (`gen_leer.py:10208-10254`):

1. **Fase 4 del modo 5**: la pregunta nunca practicada número `G3_TR` (capítulo 16).
2. **Fase 4 en una escuela nueva sin dejarla aprender** (`G3_H = 0`): `M = (G3_TR · 37 + G5_SH) mod K`. El 37 no
   comparte factores con K en los casos usados; si los compartiera, algunas cosas nunca se preguntarían (criterio,
   dicho en `gen_leer.py:1123-1125`).
3. **Reparar**: si `GJ_FIX ≠ 0`, `M = GJ_FIX − 1` (lo que rompió la racha, primero).
4. **Primera pasada** (si `gj_inpass`, [§7.9](#79-acierto-error-llegada-y-fin)): al empezar una vuelta
   (`GJ_PST = 0` o `GJ_PASS mod GJ_KN = 0`), `GJ_POF ← r_randmod(KN)`, `GJ_PST ← r_randmod(KN) + 1`, y `GJ_PST` sube de
   a uno (volviendo a 1 si pasa de `KN`) hasta que `mcd(GJ_PST, KN) = 1`. Cosa:
   `M = (GJ_PASS · GJ_PST + GJ_POF) mod KN + G3_TA`. Así cada vuelta pasa por las `KN` cosas exactamente una vez.
5. **Racha del modo 5**: vueltas de K en un orden de su suerte (`GJ_RST`, `GJ_ROF`, misma regla): capítulo 16.
6. **Por su suerte** si `G3_A ≠ 0`: `M = r_randmod(K)`.
7. **Por turno**: `M = GJ_R mod K`.

Desde el 2026-12-11 toda partida de los modos 1, 2 y 4 empieza en la primera pasada; el «por turno» de la versión
8.59 rige después de ella.

### 7.4 Nombrar (`gj_name`, `gj_piezas`)

**De una huella a tres piezas** (`gj_piezas`, `gen_leer.py:10735-10740`). Para cada uno de los tres campos de 16
bits `v` de la huella, con `L = GJ_OPEN` y `n = MU_SIDE`: `v ← v mod L²`; `x = v mod L`; `y = v / L`;
pieza = `x + n · y` (en el piso, `z = 0`, dentro de la muñeca abierta). Como la pieza depende del lugar `(x, y)` y no
del número de muñeca, una cosa ya nombrada se sigue diciendo en el mismo lugar cuando se abre otra. (Con `L` mayor,
la misma huella puede caer en otro `(x, y)`; las piezas ya guardadas en `GJ_SAY` no se recalculan.)

**Con qué nombra** (`gj_name`, `gen_leer.py:10742-10785`), según el modo:

| Modo | Huella `T5` | `GJ_WORD` |
|---|---|---|
| 1, 3 | Donde la voluntad tiraba un dado, sortea dos palabras suyas `i`, `j` en `1..NW` (`NW` = bytes de `palabras` / 16, `jz_wn`) y se queda con `j` si `bits_j · trabajo_i > bits_i · trabajo_j` (la que más bits ahorró por su trabajo, la regla con que elige las palabras para tejer; un trabajo 0 cuenta 1). La huella es el XOR de los dos qwords de esa palabra en `palabras`. Sin palabras: `r_randmod(2^31 − 1) · GOLD`. | El número de la palabra (1 si no tiene). |
| 2 | Su forma viva número `M`: la clave de su receta (`r_rec_key`, `gen_leer.py:12616`), `j1 XOR j2`. Cada forma se dice por su propia huella; nada se sortea. | Veces que se la nombró. |
| 4, 5 | La fila `G4_ROW[M]` (seña o pregunta). | Veces que se la nombró. |

En los modos 2, 4 y 5, la huella se rota a la derecha `(8 · veces) mod 64` bits antes de usarse.

**Primer nombre** (`GJ_WORD` era 0): `GJ_SAY[M] ← gj_piezas(T5)`.

**Nombrada de nuevo** (`gjn_one`): **cambia una sola pieza**. La pieza nueva sale de los 16 bits bajos de `T5`, por
la misma cuenta de `gj_piezas`; cuál de las tres se reemplaza: en los modos impares (1, 3 y también 5, porque la
condición es `GJ_ON & 1`, `gen_leer.py:10780`), `r_randmod(3)`; en los modos 2 y 4, `veces mod 3` (las veces antes de
esta), cada una en su turno.

Una pieza por error, no la palabra entera. Medido el 2026-12-10 con 32 cosas y lado 12: cambiando el nombre entero
quedó en 38 % de la ronda 700 a la 6.687 (12 cosas siempre, 20 nunca; mejor racha 4 de las 128 que hacen falta).
Cambiando una pieza: 96,8 %, 31 de 32 siempre. Un nombre nuevo entero canta una melodía que nunca oyó, así que no
puede reconocerla, falla y lo cambia entero otra vez; la voluntad de `lazo.pl` mueve una pieza y la melodía queda
cerca (`gen_leer.py:1039-1042`).

### 7.5 Cantar (`gj_sing`)

`gen_leer.py:10268-10293`: si suena una melodía, apaga las notas; arma la orden 6 con un saludo (dos si la pregunta
trae contexto, capítulo 16) y el bit 16 si está en la fase 4 sin dejarla aprender; manda la palabra de piezas de la
cosa (`GJ_SAY[M]`, o las de la pregunta nunca practicada, `G6_PZ`), precedida por la del contexto si lo hay; en
una forma suelta, cada pieza de la palabra de la cosa (no la del contexto) módulo `G5_NI` (el adaptador,
[capítulo 15](15-examen-de-las-seis-escuelas.md)). `MU_ST ← 2`, `MU_DIRTY ← 2`, `GJ_MSG += 1`.

### 7.6 Leer la melodía (`gj_notes`)

`gen_leer.py:10787-10805`. Con `T1 = min(MU_STEPS · lado², MU_TSV[104])` las notas posibles, recorre las
`⌈T1 / 64⌉` palabras de `MU_BUF` de a una; **salta las palabras en cero**; por cada bit encendido `b` de la palabra
`w`, si `64w + b < T1`, agrega la nota `64w + b` a `GJ_FEAT`. `GJ_NF` = notas.

### 7.7 Adivinar y aprender (`gj_round`)

`gen_leer.py:10806-10930`, la regla de `razar/cardumen/lazo.pl` con `lee=ritmo`:

1. **Notas**: `gj_notes`.
2. **Adivina** la cosa cuyas melodías tuvieron más de esas notas, como parte de todo lo que oyó de ella: para cada
   cosa `c` con `GJ_HEARD[c] > 0`, `s_c = Σ_f veces(f, c)` sobre las notas `f` de la melodía; gana la de mayor
   `s_c / GJ_HEARD[c]` (comparado sin dividir: `s_c · H_mejor > s_mejor · GJ_HEARD[c]`; en empate, la de número menor;
   hace falta `s_c > 0`). Si ninguna: `r_randmod(K)` (`gen_leer.py:10808-10823`).
3. **Aprende** cómo sonó la cosa que quiso decir (ella lo sabe), salvo en la fase 4 sin dejarla aprender: suma 1 a
   cada `(f, M)` de la tabla y `GJ_HEARD[M] += GJ_NF` (`gen_leer.py:10824-10833`).
4. **Acierto**: `GJ_BEST = M` y `GJ_NF > 0`. `GJ_R += 1`.
5. Anota la ronda en `juego-rondas` ([§4.2](#42-juego-rondas)).
6. Acierto, error, llegada y fin: [§7.9](#79-acierto-error-llegada-y-fin).
7. Cada K rondas, si aprende, guarda su memoria (`gj_mem`); luego lo del capítulo 16 (`G7_RDY`); `gj_save`; si
   terminó, `GJ_ON ← 0`.

### 7.8 La tabla de lo oído (`gj_find`, `gj_inc`, `gj_grow`)

Lo que aprendió se guarda por lo que oyó, no por lo que podría oír: una entrada `{cosa y nota, veces}` por cada par
que oyó de verdad. Nace con 1.024 lugares y se duplica al llenarse la mitad: el tamaño de la escuela ya no le cuesta
memoria (`gen_leer.py:1058-1063`).

- **`gj_find(clave)`** (`gen_leer.py:10118-10124`): lugar inicial `(clave · GOLD) >> (64 − GJ_HBITS)`; prueba lineal
  con máscara `GJ_HCAP − 1` hasta la clave o un lugar vacío. Devuelve el lugar y su clave (0: vacío).
- **`gj_inc(clave)`** (`gen_leer.py:10125-10131`): si está, `veces += 1`; si no, la pone con 1, `GJ_HUSED += 1` y, si
  `2 · GJ_HUSED ≥ GJ_HCAP`, `gj_grow`.
- **`gj_grow`** (`gen_leer.py:10132-10143`): `GJ_HCAP ×= 2`, `GJ_HBITS += 1`, sala nueva a cero, cada entrada vuelve a
  encontrar su lugar; la vieja se devuelve (pedido 3).
- La clave es `(nota | cosa << 40) + 1`: vale mientras una nota quepa en 40 bits y la cosa en 8.

### 7.9 Acierto, error, llegada y fin

`gj_inpass` (`gen_leer.py:10100-10104`) vale 1 si aprende donde está (`gj_lrn`: fase 0, o fase 4 con `G3_H ≠ 0`,
`gen_leer.py:10096-10099`) y `GJ_PASS < 4 · GJ_KN`.

**Fase 0 (su cubo)** (`gjr_k2`, `gen_leer.py:10876-10913`):

| Caso | Qué hace |
|---|---|
| Acierto en la primera pasada | `GJ_FIX ← 0`; `GJ_PASS += 1`; `GJ_HITS += 1`. Si cerró una vuelta (`GJ_PASS mod KN = 0`) sin errores (`GJ_LMISS = 0`), la pasada termina: `GJ_PASS ← 4·KN` (en el modo 5, eso es llegar). `GJ_LMISS ← 0` al cerrar cada vuelta. La racha no cuenta durante la pasada. |
| Acierto fuera de la pasada | `GJ_FIX ← 0`; `GJ_HITS += 1`; `GJ_STREAK += 1`. Llega si `GJ_STREAK ≥ 4K` (modo 5: `≥ K`) y no había llegado. |
| Llegar (`gjr_arr`) | `GJ_ARR ← GJ_R − (rondas que lo probaron) + 1`. Modo 5 con preguntas nunca practicadas: capítulo 16. Si `G3_B = 0`, `GJ_DONE ← 1`; si no, `G3_PH ← 2` (escuela nueva). |
| Después de todo acierto | La canta otra vez (su escuela la asienta): `gj_sing`, `GJ_ST ← 2`. |
| Error | En la pasada, `GJ_LMISS += 1`. `GJ_STREAK ← 0`; `GJ_FIX ← M + 1`; `GJ_MISS[M] += 1`; si `GJ_MISS[M] ≥ 4` y `GJ_OPEN < MU_SIDE`, abre una muñeca ([§7.10](#710-abrir-una-muñeca-en-el-juego-gj_open1)); la nombra de nuevo; `GJ_ST ← 0`. |
| Techo | Si `GJ_R ≥ GJ_CEIL`, `GJ_DONE ← 1`. |

La primera pasada nunca retrocede: un error se repara en el lugar (`GJ_FIX`) y sigue. La racha es la de siempre: 4K
aciertos seguidos (criterio del banco: cada cosa unas cuatro veces, `gen_leer.py:1033`); un error la reinicia después
de reparar la cosa.

**Fase 4 (escuela nueva)** (`gjr_k`, `gen_leer.py:10852-10875`): `G3_TR += 1`, `G3_TH += acierto`, `GJ_ST ← 0`,
`G6_PZ ← 0`, `G8_PCTX ← 0`; `GJ_HITS` no cambia y el techo `GJ_CEIL` no se mira. En el modo 5 termina la partida
cuando `G3_TR ≥ G3_KT` (todas las nunca practicadas preguntadas). En los demás modos, sin dejarla aprender
(`G3_H = 0`), termina la escuela a las `4K` preguntas: `G5_SI += 1` y, si `G5_SI ≥ G3_B`, `GJ_DONE ← 1`; si no,
`G3_PH ← 2`. Dejándola jugar (`G3_H ≠ 0`, `gjr_free`): un acierto pone `GJ_FIX ← 0` y, en la pasada, `GJ_PASS += 1`;
fuera de ella, `GJ_STREAK += 1` y con `4K` la escuela termina; tras un acierto la canta otra vez. Un error pone
`GJ_STREAK ← 0`, `GJ_FIX ← M + 1` y la nombra de nuevo. A diferencia de su cubo, aquí la pasada no termina con una
vuelta sin errores (no cuenta `GJ_LMISS`) sino al llegar a `4 · GJ_KN`, no se cuenta `GJ_MISS` ni se abren muñecas.
La escuela termina también a las `G3_H` rondas en ella.

### 7.10 Abrir una muñeca en el juego (`gj_open1`)

Un nombre tiene tres piezas y un error cambia una. Una cosa que falló tres veces tuvo sus tres cambios; si falla otra
vez no es el nombre: la escuela le queda chica para lo que tiene que distinguir, y abre una muñeca
(`gen_leer.py:1070-1076`). Medido antes de construirlo (2026-12-10): donde llegó, ninguna cosa falló más de 3 veces
(2 y 3, con 32 cosas y lado 24); donde se estancó, una falló 102.

`gj_open1` (`gen_leer.py:10152-10161`): `GJ_OPEN += 1`; orden `(GJ_OPEN << 16) | 8`; `GJ_HEARD` y `GJ_MISS` de todas
las cosas a cero; `GJ_HUSED ← 0` y la tabla de lo oído a cero (su capacidad no baja). Lo oído era de melodías que
contestaban en otra capa, por eso empieza de nuevo; los nombres (`GJ_SAY`, `GJ_WORD`) y lo que aprendieron las muñecas
de adentro quedan. En su lado más grande no abre más y sigue jugando.

### 7.11 La prueba 3 (`g3_*`)

Cosas que nunca practicó (2026-12-10 a la noche; resultado en el [capítulo 15](15-examen-de-las-seis-escuelas.md)).
Cada cosa `m` tiene dos rasgos, `a = m / B` y `b = m mod B`; cada valor de cada rasgo tiene su palabra: la `a` es la
fila `a` y la `b` es la fila `A + b` (`A + B` palabras, nombradas como en el modo 1).

- **`g3_go`** (`gen_leer.py:10937-10945`): avanza `G3_I` en ronda circular hasta una cosa de la fase (escondida si y
  sólo si la fase es 1); nombra sus dos palabras si no tienen nombre; `g3_sing`.
- **`g3_sing`** (`gen_leer.py:10947-10956`): orden 6 con dos saludos, uno por paso (bit 16 en la fase 1, sin
  aprender): las piezas de la palabra de `a` y las de `b`.
- **`g3_round`** (`gen_leer.py:10992-11043`): `GA` = la palabra de `[0, A)` y `GB` la de `[A, A + B)` cuyas canciones
  tuvieron más de estas notas, como parte de todo lo oído con ella (`g3_arg`, la misma cuenta de [§7.7](#77-adivinar-y-aprender-gj_round));
  cada rasgo acierta si coincide y hubo notas. En práctica aprende las dos palabras (`g3_learn`). Acierto: los dos.
- **Práctica**: acierto, racha y canción repetida; llega con `4 · G3_KT` seguidas (`GJ_ARR`, fase 1). Error: cambia
  una pieza de la palabra que leyó mal (si erró las dos, una por su suerte), con la misma apertura de muñecas que
  [§7.9](#79-acierto-error-llegada-y-fin). Al techo, pasa a la fase 1 igual.
- **Preguntada** (fase 1): cuenta `G3_TR`, `G3_TH`, `G3_TA`, `G3_TB`; termina a las `4 · G3_KH`, o enseguida si no
  hay escondidas.

Lo que se le da es la capacidad de decir una cosa por sus partes y de leerla por sus partes; lo que no se le da es que
funcione: las dos olas se cruzan en la escuela y la melodía de un par no es la suma de las de sus palabras
(`gen_leer.py:1082-1088`). El azar es `1/K` la cosa y `1/A`, `1/B` cada rasgo.

### 7.12 Lo que vino después

Sobre el mismo ciclo de [§7.2](#72-el-cuadro-gj_frame) a [§7.9](#79-acierto-error-llegada-y-fin):

- **Prueba 4, señas** (modo 4): la cosa es una seña vista; su nombre sale de su huella de 64 bits
  ([§7.1](#71-inicio-gj_init-gj_rooms)). [Capítulo 15](15-examen-de-las-seis-escuelas.md).
- **Escuelas nuevas** (fases 2–4, `G3_B`, `G3_H`): su cubo nacido de otra semilla y las formas de `estructuras`
  (órdenes 9 y 11), preguntada sin aprender o dejándola jugar. [Capítulo 15](15-examen-de-las-seis-escuelas.md).
- **Memoria, reparación y pasada** (`juego-memoria`, `GJ_FIX`, `GJ_PASS`): [§4.4](#44-juego-memoria),
  [§7.3](#73-qué-cosa-toca), [§7.9](#79-acierto-error-llegada-y-fin); motivo y medición en el
  [capítulo 15](15-examen-de-las-seis-escuelas.md).
- **Prueba 5, preguntas** (modo 5): cada pregunta se dice por sus propias palabras (sus tres palabras más largas, 16
  bits cada una, `razar/cuerpo/dialogos_juego.py`), de modo que dos preguntas que comparten una palabra comparten una
  pieza del piso; al llegar, en la misma escuela, se le preguntan las nunca practicadas sin aprender. Al estudiar,
  **una vuelta perfecta y listo**: la primera vuelta de la pasada sin errores es la llegada (`gen_leer.py:10884-10886`),
  y la racha es una vuelta de K en un orden de su suerte (`gen_leer.py:10889-10891`). Los diálogos se le enseñan por
  tandas (`razar/cuerpo/estudio_dialogos.py`): cada tanda nueva se suma al repertorio y la pasada recorre sólo lo nuevo
  ([§4.4](#44-juego-memoria)). Capítulo 16.
- **Su escuela contesta la charla** (`G7` en adelante): con la prueba 5 terminada en esta vida, cada línea de él se
  dice por sus palabras y se le pregunta a la escuela, en una ronda de la fase 4, sin aprender. Capítulo 16.

### 7.13 Lo que espera mientras juega

- Sus jugadas sobre sí misma ([capítulo 13](13-automejora.md)): `pb_pre` vuelve sin elegir mientras `GJ_ON ≠ 0`
  (`gen_leer.py:2224`). Un cambio de su código la haría dormir y su escuela volvería a nacer de cero.
- Lo que le dice a él no se le canta a su escuela mientras juega (`r_mus_sing`, `gen_leer.py:9794`): aprendería otras
  canciones mientras tanto. Tampoco corre `mu_pay`.
- Nada del juego está en su pensadora: la escuela es del cuerpo.

---

## 8. La escuela de todos los días

### 8.1 Nace grande, abierta a lo que guarda

`r_mus_init` (`gen_leer.py:9674-9687`): en una vida que no es de partida (`juego` ausente, modo 0 o `GJ_DONE ≠ 0`) la
escuela nace de lado `MU_MAX` y abierta al lado que guarda `escuela` (5 la primera vez: la pentatónica, como era),
acotado al lado. En una vida de partida, del lado que pide `juego` (palabra 12; 0 = 5), con `ME_OPEN` = ese lado y sin
orden 8 al nacer: la partida la abre ella.

`MU_MAX` vale **100** (`gen_leer.py:539`). Era 48 en la versión 8.59 («dale un tamaño máximo de 48», el Capitán,
2026-12-10); pasó a 100 el 2026-12-11, después de las seis escuelas («el cubo de 100 permanente, que se
automodifique»). Es número del Capitán, no medición. Su sala se paga sólo donde se escribe ([§6.2](#62-una-sala-nueva-está-limpia));
el tamaño reservado que dan las fórmulas para lado 100 con 256 olas es ≈ 2,1 GB ([§6.1](#61-al-nacer)); cuánto de eso
se paga en una vida diaria no se midió.

### 8.2 Lo que dice, cantado (`r_mus_sing`)

`gen_leer.py:9792-9822`, llamada desde la salida de una respuesta (`dse_has`, `gen_leer.py:6046`) y cuando el cuerpo
muestra la respuesta de la pensadora (`pnd_hs`, `gen_leer.py:6282`):

1. Vuelve si la escuela no nació, si hay partida o si la escuela ya contesta la charla (`G7_RDY`, capítulo 16).
2. `mu_pay` ([§8.3](#83-cuándo-abre-mu_pay)).
3. Si suena una canción, apaga las notas; si la escuela está en otra cosa (`MU_ST` 1, 2 ó 3), vuelve.
4. Cuenta las palabras de `D_OUT` (hasta 255), manda la orden 6 con esa cuenta y cada palabra como sus tres piezas,
   con la misma cuenta de `gj_piezas` pero con `L = ME_OPEN`: una palabra se canta en el piso de la muñeca abierta,
   por su lugar `(x, y)`, así es la misma palabra cuando se abre una más. Cada campo de 16 bits se toma sin signo
   (una huella negativa daba una pieza que la escuela no tiene; escribió fuera de su sala y murió, 2026-11-24,
   `gen_leer.py:9812-9813`).

### 8.3 Cuándo abre (`mu_pay`)

Lo que le dice que la escuela le queda chica es lo que ya juzga sus respuestas: su marco en más armonía, que paga o
no paga lo que dijo (`r_marco`, `wy_pay`, [capítulo 09, §9.5](09-luma-conversacion-y-respuesta.md#95-balbuceo-y-juicio-de-caminos)).
`caminos` guarda en sus dos primeros qwords cuántas veces se juzgó su camino (`WY_N`) y cuántas pagó (`WY_S`).
`mu_pay` (`gen_leer.py:9853-9882`), en una vida que no es de partida:

1. Lee `CN`, `CS` de `caminos`; `NP`, `SP` = lo visto la vez anterior; guarda `NP ← CN`, `SP ← CS`.
2. **La primera vez** (`NP = 0` y `LN = 0`): lo ya juzgado cuenta como su vida, no como veredicto: `LS ← CS`,
   `LN ← CN`; guarda `escuela` y vuelve.
3. `j = CN − NP` juzgadas nuevas; si `j ≤ 0`, vuelve sin guardar. `p = max(0, CS − SP)` de ellas pagaron.
4. Cada una de las `j` vale `x` = 16 (las `p` primeras) o 0, contra la parte de su vida que pagó,
   `e = 16 · LS / LN` (división entera; si `LN = 0`, `e = x` y la juzgada no desvía): `d = x − e`; `S += d`; `Q += d²`; `LN += 1`; si pagó,
   `LS += 1`.
5. **Veredicto** si `S² > 4Q`, es decir `|S| > 2√Q`. Si `S < 0` (por debajo de su vida) y `ME_OPEN < MU_SIDE`:
   `ME_OPEN += 1`, `S = Q = 0`, orden 8. Si `S ≥ 0`, o ya está en su lado máximo: `S = Q = 0` y queda como está. Sin
   veredicto, `S` y `Q` siguen acumulando.
6. Guarda los 56 bytes de `escuela`.

**Sólo abre**: cerrar una cuando le va bien no está hecho (`gen_leer.py:524`). La regla `S² > 4Q` es la misma que el
comentario atribuye a su plato (`gen_leer.py:522`); el factor 4 es criterio, no medición de este capítulo.

---

## 9. Las notas con su largo

Antes, cada paso duraba 4 cuadros y una nota sonaba mientras su pieza estaba despierta: todas iguales, cantara lo que
cantara su escuela. Ahora el paso es un cuadro (`MU_FRAMES = 1`, 33 ms según el comentario de `gen_leer.py:507`) y
**una nota dura hasta que llega la siguiente** (`gen_leer.py:508-514`):

- **Reproducción** (`r_mus_frame`, `gen_leer.py:11045-11059`): con `MU_ST = 4`, cada `MU_FRAMES` cuadros
  `MU_T += 1` y, si la vista de música está activa (Tab), `r_mus_notes`. Al pasar el último paso, `MU_ST ← 0` y, con
  la vista activa, se apagan las notas. Una melodía suena una sola vez por respuesta.
- **`r_mus_notes`** (`gen_leer.py:9836-9847`): recorre las `ME_OPEN²` piezas de arriba de la muñeca abierta, `x`,
  `y` < `ME_OPEN`, cada una en el lugar `x + MU_SIDE · y` de la melodía. Una nota **empieza** en el paso `t` si su
  pieza está despierta en `t` y no lo estaba en `t − 1`. La primera que empieza en un paso suelta todas las que
  sonaban (`0x7BB0`, `MU_HELD ← 1`); cada una que empieza se toca (`0x90`, nota, `MU_VEL`). Si en un paso no empieza
  ninguna, las que sonaban siguen.
- **Altura** (`r_mus_pitch`, `gen_leer.py:9832-9835`): la nota es `x mod 5` y la octava `y mod 5` (la pentatónica dando
  la vuelta): MIDI = `48 + 12 · (y mod 5) + [0, 2, 4, 7, 9][x mod 5]`. Que la cara de 5 × 5 sea la escala es
  criterio (`gen_leer.py:501-502`).
- **Velocidad**: `MU_VEL = 48` de 127, suave porque su canción es la música de su habitación (el Capitán, 2026-12-06);
  era 100. Criterio: nadie midió qué tan fuerte es suave en sus parlantes (`gen_leer.py:504-506`).

Dos notas pegadas son semifusas (33 ms); con un paso de aire, fusas; con cuatro, las semicorcheas de antes. Los largos
no los elige nadie: son el ritmo que la melodía ya traía. Lo que ella dice y lo que su escuela aprende es lo mismo:
esto es sólo cómo suena. El dibujo de la vista (`r_mus_draw`, `gen_leer.py:11060-11086`) muestra sólo el cinco por
cinco de adentro (`r_mus_bit5`).

---

## 10. Lo medido

**Partidas, 2026-12-10, versión 8.59, una vida cada partida** (sin primera pasada ni reparación, que son del
2026-12-11):

| Cosas | Escuela | Resultado |
|---|---|---|
| 4 | lado 5 | llegó en la ronda 33 (84 canciones) |
| 8 | lado 5 | no llegó en 1.984 rondas (palabra entera) |
| 8 | lado 12 | llegó en la 682 (palabra entera) |
| 32 | lado 12 | palabra entera: estancada en 38 %. Una pieza: estancada en 96,8 %, 31 de 32 |
| 32 | lado 24 | llegó en la 60, y con la escuela de frente en la 94 (73 segundos) |
| 32 | lado 48 entero | llegó en la 64 |
| 32 | **muñecas, máximo 48, desde 2** | **abrió sola hasta lado 18 y llegó en la 1.709** |

Otras mediciones del mismo día, con su fuente:

- Con 8 cosas y escuela de lado 5: 87 de 100 aciertos tras 1.300 rondas, sin llegar; la voluntad de Razar llegó en 14
  a 53 (cubos de 4 y de 7). De ahí salió pedir el lado en `juego` (`gen_leer.py:1293-1299`).
- Palabra entera, 32 cosas, lado 12: 38 % de la ronda 700 a la 6.687, 12 cosas siempre y 20 nunca, mejor racha 4 de
  128 (`gen_leer.py:1039-1041`).
- Fallos por cosa: donde llegó, 2 y 3 (32 cosas, lado 24); donde se estancó, 102 ([§7.10](#710-abrir-una-muñeca-en-el-juego-gj_open1)).
- Equivalencia de la escuela nueva con la de antes: [§6.8](#68-que-sigue-siendo-la-misma-escuela).
- Memoria que dejó de pedirse: tabla de lo oído, 520 MB con lado 24 y 32 cosas; tabla de respuestas en bytes, 255 MB
  con lado 48; sala de la melodía, 32 MB con lado 48 ([§3.5](#35-filas-tabla-de-lo-oído-y-lista-de-notas),
  [§6.6](#66-la-respuesta-un-bit-por-nota)).

Para comparar ([`cardumen.md`](../razar/cardumen.md), «Razar contra una red convencional», 2026-11-04): la voluntad de
Razar, con 16 cosas en 7³, 35 a 102 rondas en 5 de 5 semillas; EGG, con 16, no llega en 320.000 juegos en 0 de 5. Con
32 no jugó ninguno de los dos.

Lo medido después (seis escuelas, 216 de 216; memoria tras un renacer; prueba 3 con 48 de 48 nunca vistas) está en el
[capítulo 15](15-examen-de-las-seis-escuelas.md); lo de la charla por el cubo, en el capítulo 16.

---

## 11. Operación

| Para | Cómo |
|---|---|
| Pedir una partida | Escribir `juego` ([§4.1](#41-juego)): modo, K, ceros, techo 12.000, lado máximo, lado abierto (14 palabras en la versión 8.59; hasta 24 para las pruebas posteriores) y hacerla renacer. |
| Verla | `juego` (estado) y `juego-rondas` (16 bytes por ronda, [§4.2](#42-juego-rondas)). |
| Seguir una partida cortada | No borrar `juego` ni `juego-memoria`: al renacer sigue ([§7.1](#71-inicio-gj_init-gj_rooms)). |
| Ver cuánto abrió su escuela de todos los días | Primera palabra de `escuela` ([§4.3](#43-escuela)). |
| Comprobar que la escuela es la misma | Seis partidas de `razar/cardumen/voluntad_juego.jsm` con la escuela de antes y la de ahora; `razar/cardumen/conserva_prueba.sh`. |
| Oír las notas | Tab ([capítulo 10, §10.7](10-luma-pantalla-lluvia-y-organos-vivos.md#107-vista-de-música-tab)). |

---

## 12. Constantes y límites

| Constante | Valor | Qué es | Origen | Fuente |
|---|---|---|---|---|
| `MU_N` | 5 | Lado por omisión y de la primera muñeca diaria; la cara de 5 × 5 es la pentatónica. | Criterio | `gen_leer.py:501` |
| `MU_MAX` | 100 | Lado máximo de la escuela diaria. | Del Capitán (48 hasta el 2026-12-11) | `gen_leer.py:539` |
| `MU_FRAMES` | 1 | Cuadros por paso. | El más corto que tiene su ventana | `gen_leer.py:507` |
| `MU_VEL` | 48 | Velocidad MIDI. | Criterio | `gen_leer.py:504` |
| `MU_GWAVES`, `MU_GSTEPS` | 4, 4.096 | Olas y pasos de una canción en una vida de partida. | Criterio ([capítulo 15](15-examen-de-las-seis-escuelas.md)) | `gen_leer.py:538` |
| `MU_WORDS` | 149 | Palabras de la respuesta más larga con lado 5; ya no se usa (la sala de la melodía crece). | — | `gen_leer.py:503` |
| `GJ_SAVE` | 112 | Bytes de `juego` en `GJ`. | — | `gen_leer.py:1289` |
| K | ≤ 255 | La ronda guarda la cosa en ocho bits. | Formato | `gen_leer.py:1289-1292`, `gen_leer.py:9932` |
| Techo | 12.000 | Rondas, el del banco. | Lo escribe quien pide | archivo `juego` |
| Llegada | 4K seguidas | Cada cosa unas cuatro veces. | Criterio del banco | `gen_leer.py:1033` |
| Fallos para abrir | ≥ 4 | Tres cambios de pieza agotados. | Regla de tres piezas; medido que donde llegó ninguna pasó de 3 | `gen_leer.py:10910` |
| 37 | | Paso del orden de las preguntas en una escuela nueva. | Criterio | `gen_leer.py:10215` |
| Tabla de lo oído | 1.024 lugares, ×2 a la mitad | | Regla de la casa: se usa lo que se necesita | `gen_leer.py:10040` |
| `S² > 4Q` | | Veredicto de `mu_pay`. | Criterio | `gen_leer.py:9870` |
| 100, mitad | | Umbral y armonía de una pieza al despertar. | Motor de Razar | `cardumen_cubo.jsm:1241`, `cardumen_cubo.jsm:1246-1289` |
| Tasa inicial | 20 | | Motor de Razar | `cardumen_cubo.jsm:609` |
| Lado | 2 ≤ `LIM` ≤ `n` ≤ 255 | Bits 16–23 de las órdenes 5 y 8. | Formato | `cardumen_cubo.jsm:305-322` |
| Saludos | ≤ 255 por canción, ≤ `WCAP` | | Formato | `cardumen_cubo.jsm:144-167` |

---

## 13. Observaciones de verificación

Hallazgos de la lectura del código para este capítulo; ninguno se probó corriendo a Luma.

- **`GJ_CEIL = 0` termina la partida en la primera ronda**: la condición es `GJ_R − GJ_CEIL ≥ 0`
  (`gen_leer.py:10915`). Quien pide una partida tiene que escribir el techo.
- **El campo de notas de `juego-rondas` no tiene ancho propio**: `GJ_NF << 24` se combina por OR con los bits 40–43 y
  50; una melodía de 65.536 notas o más los pisaría (`gen_leer.py:10839-10841`). No se sabe si alguna partida llegó a
  ese número.
- **Modo 2 no comprueba que K sea el número de formas vivas**: `form_addr(GJ_M)` se usa para cualquier `M < K`
  (`gen_leer.py:10767`).
- **Una vida de partida que ya terminó** canta lo que dice con `ME_OPEN` = lado entero (`gen_leer.py:9679`), aunque la
  escuela haya quedado abierta a `GJ_OPEN`: las piezas pueden caer en una muñeca cerrada. `press` no comprueba que una
  pieza esté abierta (`cardumen_cubo.jsm:857-907`).
- **`mu_pay` actualiza `NP`, `SP` en memoria antes de saber si hay juzgadas nuevas** y, si no las hay, vuelve sin
  guardar `escuela` (`gen_leer.py:9857-9860`). Cuando su camino se reemplaza, `WY_N` vuelve a 1
  ([capítulo 09, §9.5](09-luma-conversacion-y-respuesta.md#95-balbuceo-y-juicio-de-caminos)) y la diferencia es
  negativa: esas juzgadas no cuentan hasta que `WY_N` supere lo visto. Efecto en ejecución no verificado.
- **Un repertorio que creció, fuera del modo 5, puede elegir una cosa fuera de rango**: la lectura de
  `juego-memoria` pone `G3_TA` = K guardado en cualquier modo (`gen_leer.py:10076-10079`), `gj_setkn` sólo lo descuenta
  en el modo 5 (`GJ_KN = K` en los demás) y la primera pasada suma `G3_TA` siempre
  (`M = (...) mod GJ_KN + G3_TA`, `gen_leer.py:10232`). En los modos 1, 2 y 4, seguir una partida cortada con un
  `juego` de K mayor que el guardado daría `M ≥ K`, fuera de las filas. No se sabe si ocurrió.
- **La semilla de una escuela nueva no está acotada a 16 bits**: `(RNG & FFFFh) + 1 + G5_SI` puede valer `10000h` o
  más (`gen_leer.py:10178`); desplazada 24 bits, ese bit cae en el bit 40, el campo de pasos de la orden 5, que con
  `mu_gx` queda en 4.097, y la hija toma como semilla sólo los 16 bits bajos (`cardumen_cubo.jsm:364-372`).
  Probabilidad `(G5_SI + 1) / 65.536` por escuela (cálculo, no medición); efecto menor.
- **La escuela termina ante cualquier orden que no conoce** (no sólo la 3) (`cardumen_cubo.jsm:116-137`).
- **`gj_open1` no achica la tabla de lo oído**: la pone a cero con la capacidad que tenía.
- **`GJ_LB2` (12 bytes) y `G5_LB` (11 bytes) pisan palabras sin uso** (`_gj1`, `_g5a`); `G5_MLB` (13 bytes) termina en
  `GJ + 684`, antes de `GJ_FIX`.
- **Capítulos anteriores desactualizados**: el [capítulo 10, §10.7](10-luma-pantalla-lluvia-y-organos-vivos.md#107-vista-de-música-tab)
  da `MU_FRAMES = 4` y líneas viejas; el [capítulo 08](08-luma-cuerpo-procesos-y-casa.md) da la orden 5 con
  `MU_N << 16` (ahora `MU_SIDE << 16` y, en una partida, `mu_gx`); el [capítulo 07, §4.2](07-razar-cardumen-canto-hilos.md#42-cardumen_cubojsm-protocolo)
  es anterior a las órdenes 8, 9 y 11 y a la orden 5 ampliada. Las referencias de líneas de la versión anterior de este
  capítulo (`:1045`, `:727`, `:9486`, ...) ya no valen; las de aquí se buscaron por etiqueta.

---

## 14. Lo que no está probado

- **Una vida por partida.** Con 32 cosas llegó cuatro veces (rondas 60, 94, 64 y 1.709), pero cada tamaño tiene una o
  dos vidas: son llegadas, no un rango como el de Razar con cinco semillas. Y su escuela no es idéntica a la del
  banco.
- **El modo 2**, sus ocho formas vivas, está escrito y no se jugó.
- **Abrir una muñeca charlando** no se vio: hace falta que varias respuestas no paguen. Tampoco se midió cuánta memoria
  paga la escuela diaria de lado 100.
- **Achicarse** no está hecho: la escuela sólo abre. En el juego cada partida arranca chica de nuevo.
- **Las notas con su largo** no las escuchó quien las programó.
- Leer la melodía para adivinar está sólo en el juego; en la charla diaria la guía es el pago de su marco (la charla
  contestada por la escuela es del capítulo 16).
- No se corrió la batería completa del proyecto; sí las pruebas de la escuela.
- Encontrar el tamaño sola costó 1.709 rondas contra 64 dándoselo grande: es el precio de medirse.
- Las mediciones de [§10](#10-lo-medido) son de la versión 8.59: no se repitieron con la primera pasada y la
  reparación de la racha del 2026-12-11.
- Las observaciones de [§13](#13-observaciones-de-verificación) son de lectura del código, sin corrida.
