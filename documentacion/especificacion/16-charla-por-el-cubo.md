# 16. Luma: la charla por el cubo, el libro del tema y el juez de lo aprendido

Este capítulo especifica el camino que recorre hoy una línea que el usuario le escribe a Luma cuando su juego de
preguntas (la prueba 5 del juego, modo 5) está cargado: cómo la línea se convierte en una huella de tres palabras, cómo
su escuela (el cubo, `razar/cardumen/cardumen_cubo.jsm`) la oye en una ronda sin aprender, cómo la conjetura de la
escuela se acepta, se encadena, se parte en dos preguntas o se rechaza, cómo se le pide al usuario que enseñe o
corrija, cómo lo enseñado se estudia en el mismo instante, qué se le entrega a la voz (el proceso pensador) y cuándo
lo que trae la voz se muestra y se aprende (`g7_share`, `g9_judge`), y qué hace la voz cuando busca en sus libros el
libro que trata del tema (`BKC`, `dbk_set`, `BKO`) y dice sus oraciones tal como están escritas. Cubre también los
archivos de la casa que todo esto lee y escribe (`dialogos`, `dialogos-r`, `dialogos-c`, `dialogos-vivos`,
`huella-charla`, `pasos`, `mitad`, `respuesta`, `pregunta`, y las palabras de `juego` que se tocan), los guiones que
los preparan al nacer (`razar/cuerpo/dialogos_juego.py`, `estudio_dialogos.py`, `mitad_dialogos.py`,
`pasos_dialogos.py`, `razar/cuerpo/luma.sh`) y el índice de sus libros (`razar/cuerpo/indice_libros.py`), construido y
no conectado. No cubre: el juego de Lewis, la escuela por dentro, el protocolo de órdenes y el bloque `GJ` hasta `G5`
([capítulo 14](14-juego-escuela-y-notas.md)); el examen de las seis escuelas, la memoria de una partida cortada, la
primera pasada y la racha en general ([capítulo 15](15-examen-de-las-seis-escuelas.md)); el protocolo entre el cuerpo y
el pensador, la búsqueda de líneas (`r_dlg_answer`), el paso `sigue`, las costumbres (`r_canto`) y la mitad
(`dh_half`) en todo lo que no cambió ([capítulo 09](09-luma-conversacion-y-respuesta.md)); el formato general de la
casa ([capítulo 08](08-luma-cuerpo-procesos-y-casa.md#8-formato-de-la-casa)). Los cambios completos de las dos
versiones que trajeron esto: [`avanzada-v8.63.diff`](../razar/datos/avanzada-v8.63.diff) y
[`avanzada-v8.77.diff`](../razar/datos/avanzada-v8.77.diff); el resumen vigente del trabajo está en
[el mapa de la charla por el cubo](../razar/mapa-charla-por-el-cubo.md).

---

## 1. Convenciones

### 1.1 Fuentes y citas

- Rigen las convenciones del [capítulo 09, §1.1](09-luma-conversacion-y-respuesta.md#11-fuentes-y-citas) y del
  [capítulo 14, §1.1](14-juego-escuela-y-notas.md#11-fuentes-y-citas). `gen_leer.py:N` abrevia
  `razar/cuerpo/gen_leer.py:N` (13.590 líneas a la fecha de este capítulo, 2026-12-13). Toda otra ruta se da completa,
  relativa a la raíz del proyecto, o abreviada al nombre del guion cuando vive en `razar/cuerpo/`.
- Cada etiqueta del código emitido se cita con la línea de su `o("etiqueta:")`, buscada de nuevo al escribir este
  capítulo. Los números de línea de capítulos anteriores que citan este mismo código pueden haber quedado corridos.
- El comportamiento especificado es el del código emitido (`J(...)`, `jl`, `js`, ...), no el de los comentarios `; ...`
  ni el de las notas de versión. Donde un comentario o una nota dice otra cosa que el código, se señala en
  [§15](#15-observaciones-de-verificación).
- Los desplazamientos se obtuvieron evaluando la cabecera del generador (`gen_leer.py:1-1360`) sin ejecutar `make()`.
- Un número marcado **criterio** no sale de una medición; uno marcado **medido** lleva su fecha y sus condiciones.

### 1.2 Registros, salas y accesos

| Elemento | Significado | Fuente |
|---|---|---|
| `jl(r, OFF)` / `js(r, OFF)` | Lectura/escritura del qword `[JZP] + OFF`, la sala del juez (8.224 bytes). Todos los campos `G6` a `G12` viven en ella. | [capítulo 14, §1.2](14-juego-escuela-y-notas.md#12-registros-salas-y-accesos) |
| `dl` / `ds` / `da` | Lectura, escritura y dirección en la [sala de la palabra](09-luma-conversacion-y-respuesta.md#21-la-sala-de-la-palabra-dlr-32768-bytes) (`D_IN`, `D_OUT`, `D_C`, `D_WORDS`, ...). | capítulo 09, §1.2 |
| `gl` / `gs` | Lectura/escritura en el bloque propio `B` (`T0`, `T2`, `T3`, `BP`, `BE`, `JZP`, ...). | capítulo 09, §1.2 |
| `ld` / `st` | Variables globales con nombre (`PKID`, `PREADY`, `PBUSY`, `PTASK`, `CNB`, `EXN`, `EXR`, ...). | capítulo 09, §1.2 |
| `r_alloc(j1)` | Una sala nueva de `j1` bytes ([pedido 2](04-nucleo-abi-de-pedidos.md#92-memoria-y-cajas)). Ninguna de las salas pedidas en este capítulo se devuelve con el pedido 3 (búsqueda de `jldi j10, 3` sobre sus punteros, sin resultados). | capítulo 09, §1.2 |
| `r_open`, `r_file`, `r_tocar(12, etiqueta)` | Abrir por etiqueta; 5 leer, 6 escribir, 7 cerrar, 38 posicionar (`j11 = −1`: al final, tamaño en `j13`). El pedido 12 borra la etiqueta: borrar y abrir deja un archivo nuevo. | capítulo 09, §1.2 y §11.6 |
| `brg_cp` | Copia `j3` bytes de `j2` a `j7 + j4`, sin pasar de `j8`; deja en `j4` la posición final. | uso en `gen_leer.py:6152`, `gen_leer.py:10427` |
| `GJ` | Base del bloque del juego en la sala del juez: `GJ = 6.304`. En este capítulo un desplazamiento `+d` es relativo a `GJ`; el absoluto en la sala del juez es `6.304 + d`. | [capítulo 14, §3.1](14-juego-escuela-y-notas.md#31-el-bloque-gj-en-la-sala-del-juez) |

### 1.3 Tres huellas de palabra

En este capítulo conviven tres maneras de oír una palabra. No son intercambiables:

| Nombre | Cálculo | Quién la usa | Fuente |
|---|---|---|---|
| **Huella de 64 bits** | FNV-1a de 64 bits sobre los puntos de código base de cada letra (sin tildes por la tabla `D_BAS`); palabra = letras según `bw_letter`. | `r_dlg_words`, `bw_word`, `dh_wl`, `g9_judge`, la búsqueda en libros. | [capítulo 09, §1.3](09-luma-conversacion-y-respuesta.md#13-letras-palabras-y-huellas) |
| **Pieza de 16 bits** | Texto en minúsculas sin tildes; palabras = rachas de `[a-z0-9]`; FNV-1a de 32 bits (base `0x811C9DC5`, primo `0x01000193`) sobre sus bytes; luego `(h XOR (h >> 16)) AND 0xFFFF`. | `g7_print` (en Janax), `dialogos_juego.fnv16` (en Python); por lo tanto `dialogos`, `dialogos-c`, `pasos`, `mitad`. | `gen_leer.py:10295-10348`; `dialogos_juego.py:17-27` |
| **Pieza de 16 bits sobre bytes crudos** | El mismo FNV-1a de 32 bits y el mismo plegado, sobre los bytes de una racha de letras ASCII o bytes ≥ 128, con sólo `A`-`Z` pasadas a minúscula: las letras con tilde entran como sus bytes UTF-8. | `g7_share`, sólo para preguntar si una palabra es de `mitad`. | `gen_leer.py:10461-10470` |

**Huella de frase** (en el código, *print*): tres piezas de 16 bits en los bits 0–15, 16–31 y 32–47 de un qword; los bits
48–63 valen 0. Es la identidad de una pregunta en todo el capítulo: dos líneas con la misma huella de frase son la
misma pregunta, cualquiera sea el resto de su texto.

**Partes compartidas** (`parts_shared`, `gen_leer.py:9919-9927`): dadas dos huellas de frase `A` y `B`, se recorren las
tres partes de `A`; una parte cuenta (suma 1 a `j5`) si no es de la mitad (`g10_hf`, [§8.1](#81-partes-compartidas-y-la-mitad)),
no repite una parte anterior de `A`, y es igual a alguna de las tres partes de `B`. El resultado va de 0 a 3.

---

## 2. Qué es

Desde el 2026-12-12 la charla con Luma pasa por la misma escuela con la que aprendió las señas. Su repertorio de
preguntas y respuestas se le enseña como el juego de señas, por tandas, y una vez que la escuela de esta vida las
sabe, cada línea del usuario se dice a la escuela por tres de sus palabras y la escuela contesta qué pregunta es. Lo
que la escuela sabe se contesta en el acto; lo que no sabe va a la voz, que lo busca en sus libros; si nadie lo sabe,
Luma pregunta cómo se contesta, y lo que el usuario contesta se estudia en el mismo instante.

### 2.1 Decisiones de diseño que el código implementa

Tomadas del [mapa](../razar/mapa-charla-por-el-cubo.md), §1. Las palabras citadas son del autor del proyecto.

| Decisión | Dónde quedó en el código |
|---|---|
| El cubo contesta; la pensadora deja de contestar la charla, pero no se apaga ("desconectarla, no borrarla"): sigue con su estudio, la lluvia y su retrato. | `r_pens_ask` desvía la línea a `g7_ask` cuando `G7_RDY = 1` ([§7.1](#71-la-línea-llega-r_pens_ask)). |
| Fusión: el cubo es la brújula, la pensadora la voz ("Luma improvisa, la brújula orienta"). | `G7_HINT`, `G7_CB`, `g7_share` ([§10](#10-lo-que-se-muestra-y-lo-que-se-le-da-a-la-voz)). |
| Lo aprendido vive en ella, no en los pesos del cubo ("sus pesos no dicen nada, lo que aprendió es la memoria"). | La escuela nace nueva en cada vida y se le pregunta sin aprender ([§6.5](#65-la-escuela-de-esta-vida-queda-lista)). |
| Aprendizaje rápido: una vuelta perfecta y listo; las preguntas de control se quedan. | `GJ_LMISS`, `GJ_RST`/`GJ_ROF`, `GJ_KN` ([§6.4](#64-primera-pasada-y-racha-en-la-prueba-5)). |
| Estudiar de a porciones que se puedan digerir, sumando al repertorio. | `estudio_dialogos.py`, `gro_ok` ([§6.2](#62-estudio_dialogospy-el-repertorio-por-tandas), [§6.3](#63-carga-de-la-prueba-5-en-el-cuerpo)). |
| Una regla para todo átomo; lo que no se entiende se asocia a lo más próximo. | La clase por dos partes compartidas, la clase por respuesta igual ([§8](#8-clase-encadenar-y-preguntas-dobles), [§9.4](#94-estudiar-en-el-instante-g9_grow)). |

### 2.2 Lo construido, por commit

Del [mapa](../razar/mapa-charla-por-el-cubo.md), §2, completado con el historial de `gen_leer.py`:

| Qué | Dónde | Commit |
|---|---|---|
| Juego de preguntas (modo 5): cada pregunta por tres de sus palabras; las nunca vistas, sin aprender | `G6`, `dialogos_juego.py` | c868b66 |
| El cubo contesta la charla: huella de la frase, una ronda de fase 4, la respuesta de lo adivinado | `G7`, `r_pens_ask`, `r_g7_show` | e28492e |
| Fusión: la pensadora recibe la frase y la respuesta del cubo; se dice sólo si comparte una palabra fuerte | `G7_HINT`, `g7_share`, `pnd_him` | 93f3914 |
| Sin repaso al nacer: directo a las nunca vistas | `luma.sh` | 102b05f, 883c9fb |
| Su voz no le canta encima al cubo cuando contesta | `r_mus_sing` | 102b05f |
| El repertorio crece: una memoria de menos preguntas vuelve a su lugar | `gro_ok`, `estudio_dialogos.py` | 3644bb5 |
| Una vuelta perfecta termina la pasada; estudiando, es la llegada | `GJ_LMISS`, `gjr_arr` | 13c0af7, e57a28e |
| Sus vueltas pasan sólo por lo nuevo | `G3_TA`, `GJ_KN`, `gj_setkn` | da9e9b6 |
| La pregunta se oye con su contexto (dos saludos: contexto, pregunta) | `G8`, `dialogos-c` | 8bb8faf |
| Vigía "Cómo aprende" | `razar/vigia/vigia_teje.py` | 2ef5ad2, d2cb5c8 |
| La pensadora no contesta antes que la escuela | `pna` (espera en `G7_PBUF`) | bbf540d |
| Lo enseñado se estudia en el instante; la oración es un átomo | `g9_grow`, `G9_LV`, `G9_T` | 22e5f70, 204e1ff, 4335107 |
| Su voz mastica lo que dijo la escuela | `pnd_him` | 20e7b29 |
| Escuela y pensadora se ayudan | `pnd_h0` | e318ca0, 3cdb31e |
| Se la puede corregir; sólo una corrección reemplaza | `G9_QBUF`, `G9_REPL`, `=` | 08092fa, a7b72c6 |
| Encadena con la regla de `encadena` | `G10`, `pasos_dialogos.py` | ce70017, cdc6a4c |
| La mitad no cuenta como palabra compartida | `G10_MB`, `parts_shared` | 5d72333, 61b0882 |
| Preguntas dobles; lo más hondo primero | `G11` | 1202e99, ef2b0cb |
| Si ella preguntó, la última palabra es del usuario | `G9_REPL` en `pnd_hj` | 60cba25 |
| Su memoria siempre vuelve, aunque no coincida con el repertorio | `gro_ok` | b0e243f |
| La pregunta que sabe la contesta su repertorio directo | `g7a_m0` | 5cdc175 |
| El Libro y sus libros dicen sus oraciones tal cual | `wysg_pd` con `CNB = 5` | e064f74 |
| Contesta el libro que trata del tema; pregunta sólo si sus libros no saben | `G12`, `dbk_set`, `r_g7_show` (`G7_HINT = 4`) | 78a9074 |
| La respuesta tardía no se muestra bajo otra pregunta | `G7_QN`, `G7_QS` | c02c80c |
| Lo que trae la voz se dice y se aprende sólo si habla de lo preguntado | `g9_judge` | 3f78765 |

Repertorio: `razar/dialogos/lote-00.txt` a `lote-07.txt` (30, 16, 16, 16, 16, 16, 16 y 11 líneas a la fecha) y
`razar/dialogos/nunca-vistas.txt` (16 líneas). Guardia de lotes fuera del repositorio:
`E:\tmp\estudio\guardia_estudio.py` (parte en `parte.txt`, lote actual en `lote.txt`), según el mapa.

### 2.3 La regla de los lugares en todos los átomos

Del [mapa](../razar/mapa-charla-por-el-cubo.md), §4: un lugar es lo que el átomo tiene antes y después; dos átomos que
comparten dos lugares son de una clase. Sólo cambia el tamaño del átomo. El operador es el Venn de `asociar`:
`A ∩ B` mide qué tan próximos son, `A ∖ B` lo que aporta lo nuevo, `B ∖ A` lo que se puede imaginar o preguntar.

| Átomo | Su lugar | Lo que emerge | Estado (según el mapa) |
|---|---|---|---|
| Letra | las letras vecinas | las tildes (*a ~ á*) | hecho en `hilos` (partes, letra) |
| Terminación / comienzo | la raíz | plural, género, verbos; *in-, re-, des-* | hecho en `hilos` (partes) |
| Signo | lo que abre y lo que cierra | comillas, preguntas, paréntesis | hecho (`e07b7f1`) |
| Palabra | la de antes y la de después | clases de palabras | hecho (nitidez, `dd_`) |
| Oración | su contexto y su respuesta | paráfrasis: preguntas que se contestan igual | lo que sigue |
| Párrafo | las charlas de alrededor | temas | después |

Lo que de la fila "oración" ya está en el código de este capítulo: dos preguntas con la misma respuesta son de una
clase y la nueva se dice con la primera parte de la primera ([§9.4](#94-estudiar-en-el-instante-g9_grow),
[§6.1](#61-dialogos_juegopy-la-huella-de-cada-pregunta)); una línea que comparte dos partes con la pregunta más
próxima es de su clase ([§8.2](#82-la-clase-de-lo-más-próximo)); la pregunta llega con su contexto
([§7.4](#74-la-ronda)).

Antecedentes que el diseño reutiliza (mapa, §3): la regla de los lugares para la palabra (`release-v5.93.md`,
`gen_leer.py`, `dd_`); la nitidez (`razar/nitidez.md`, Razar v0.3); la pregunta oída con su contexto (commit
`5e12dcc`, `razar/cardumen.md`, "El contexto"); qué hace cada signo por contexto (commit `e07b7f1`,
`razar/lectura.md`); las piezas de las palabras (commit `d87280d`; [capítulo 07, §3.17](07-razar-cardumen-canto-hilos.md));
cada voto imaginado con su mecanismo (`razar/cardumen.md`, 2026-11-09); la regla del hueco (`gen_leer.py`, sobre
`LN_WRD`); asociar como Venn de población infinita (`mecanismos-y-equivalencias.md` §2.18); elección mutua contra el
encadenamiento (`mecanismos-y-equivalencias.md` §3.9).

---

## 3. El turno completo

### 3.1 Precondiciones

| Estado | Qué pasa con una línea | Fuente |
|---|---|---|
| `G7_ANS = 0` (no hay juego de preguntas cargado en esta vida) | Camino del pensador, como en el [capítulo 09, §3](09-luma-conversacion-y-respuesta.md#3-protocolo-de-entrada-de-enter-al-pensador). | `gen_leer.py:6148`, `pna_th` (`:6189`) |
| `G7_ANS ≠ 0`, `G7_RDY = 0` (la escuela de esta vida todavía no terminó de preguntarse las nunca vistas, o está estudiando algo enseñado) | La línea se escribe en `dialogo` como `vos: ...`, se muestra, y queda esperando en `G7_PBUF` (un solo lugar: una segunda línea pisa a la primera). | `gen_leer.py:6148-6153` |
| `G7_RDY = 1` | La línea va a la escuela (`g7_ask`). | `pna_cr` (`:6154`) |

`G7_RDY` no se guarda en `juego` (está fuera de las 24 palabras que se guardan); vale 0 al nacer y se pone a 1 cuando
la prueba 5 termina en esta vida ([§6.5](#65-la-escuela-de-esta-vida-queda-lista)).

### 3.2 Secuencia

```
Enter ──► r_pens_ask (gen_leer.py:6146)
          G7_RDY=1: "vos: <línea>" a dialogo; se muestra; G7_QN += 1; G7_BUF ← línea; g7_ask
g7_ask (10349)
  1  G9_TEACH≠0, escuela quieta, la línea no termina en '?' ─► es la respuesta pedida: g9_live; HINT 3; r_g7_show
  2  la escuela canta (G7_ON=1) ─► la línea espera en G7_PBUF
  3  contexto: huella de lo último que mostró la escuela (G7_AP) ─► G8_PCTX
  4  g7_print: sin palabras ─► "no se" (HINT 2)
  5  termina en '?' ─► queda como su última pregunta (G9_QBUF, G9_QPR)
  6  lo enseñado en esta vida (G9_MEM), lo más nuevo primero ─► HINT 1
  7  la misma huella que una pregunta del repertorio (g11_find) ─► HINT 1
  8  huella-charla; una ronda de la prueba 5, fase 4, sin aprender (G7_ON=1)
ronda: gj_frame ─► gj_sing (contexto y pregunta) ─► gj_round (capítulo 14, §7)
g7_done (10398)
  a  sin nota, sin conjetura o respuesta vacía ─► "no se" (HINT 2)
  b  la conjetura tiene su misma huella ─► g9_live; HINT 1
  c  la línea son dos preguntas que sabe (g11_two) ─► las dos respuestas; g9_live; HINT 1
  d  comparte ≥ 2 partes con la conjetura ─► de su clase; g9_live; HINT 1
  e  g11_two de nuevo; encadena (g10_chain) ─► g9_live; HINT 1
  f  no es pregunta y hay una última pregunta ─► "¿qué tendría que contestar a «...»?"; HINT 3
  g  ─► "¿me enseñás a contestar a eso?"; HINT 4
  r_g7_show; si esperaba una línea en G7_PBUF ─► g7_ask con ella
r_g7_show (6164)
  HINT 4 y la voz libre ─► no se muestra todavía
  si no ─► D_OUT ← respuesta; "respuesta" ← respuesta
  HINT 1, 2, 4 y la voz libre ─► "pregunta" ← línea [+ " " + respuesta si HINT 1]; G7_QS ← G7_QN
r_pens_done (6229) ─► pnd_him (6240)
  G7_QN ≠ G7_QS ─► la respuesta de la voz es tardía: no se muestra
  HINT 1 ─► se dice "respuesta de la escuela + voz" sólo si g7_share
  HINT 4 ─► g9_judge: pasa ─► se dice y se aprende; no pasa ─► "¿me enseñás...?"
  HINT 2 ─► se dice lo que trae la voz
r_pens_done sin texto ─► pnd_nada (6287): HINT 4 ─► "¿me enseñás...?"
```

### 3.3 Resultado según el camino

| Camino | Lo que se muestra | `G7_HINT` | Qué se aprende | La voz |
|---|---|---|---|---|
| Respuesta a "¿me enseñás?" ([§9.1](#91-pedir-que-le-enseñe)) | La línea de él, tal cual | 3 | La línea anterior con esta respuesta (`g9_live`) | No se la llama |
| Respuesta a "¿qué tendría que contestar?" ([§9.2](#92-la-corrección)) | La línea de él | 3 | Su última pregunta con esta respuesta, marcada `=` | No |
| Lo enseñado en esta vida (`G9_MEM`) | Esa respuesta | 1 | Nada | Brújula |
| Misma huella que una del repertorio | Su respuesta | 1 | Nada | Brújula |
| Conjetura con su misma huella | La respuesta de la conjetura | 1 | Línea + respuesta (`g9_live`) | Brújula |
| Dos preguntas que sabe | Las dos respuestas, separadas por un espacio | 1 | Línea + ambas | Brújula |
| Dos partes compartidas con la conjetura | La respuesta de la conjetura | 1 | Línea + respuesta | Brújula |
| Encadenado | La respuesta de la pregunta alcanzada | 1 | Línea + respuesta | Brújula |
| Sin palabras o sin nota oída | `no se` | 2 | Nada | Recibe la línea sola; lo que trae se dice |
| Corrección pedida | `¿qué tendría que contestar a «P»?` | 3 | Lo que él diga después | No |
| No sabe | `¿me enseñás a contestar a eso?` (diferido si la voz está libre) | 4 | Lo que traiga la voz si pasa el juez, o lo que él diga | Recibe la línea sola |

---

## 4. Estructuras en memoria

### 4.1 Los bloques `G6` a `G12` en la sala del juez

`G5 = GJ + 576`; `G6` empieza en `G5 + 144`, `G7 = G5 + 176`, `G8 = G7 + 280`, `G10 = G8 + 304`,
`G11 = G10 + 128`, `G12 = G11 + 64` (`gen_leer.py:1182-1288`). El bloque termina en `GJ + 1.600`, dentro de los 1.792
bytes que la sala del juez reserva al juego. Ninguno de estos campos está entre las palabras que se guardan en
`juego` (`GJ_SAVE = 112` bytes más las diez de `G3`).

| Desp. | Campo | Contenido | Fuente |
|---|---|---|---|
| +720 | `G6_ROW` | Puntero: las preguntas nunca practicadas, `G3_KT` entradas de 16 bytes `{huella de frase, cosa}`. Durante una ronda de la charla, su entrada 0 se reemplaza ([§7.3](#73-g7_ask)). | `gen_leer.py:1182`, `:9974`, `:9978` |
| +728 | `G6_PZ` | Piezas (`gj_piezas`) de la pregunta que se canta en la fase 4; 0: se canta la palabra de la cosa (`GJ_SAY`). | `gen_leer.py:10212`, `:10282` |
| +736 | `G6_LB` | Etiqueta `dialogos` (8 bytes). | `gen_leer.py:9975` |
| +744 | | Sin uso. | |
| +752 | `G7_RDY` | 1: la escuela de esta vida está lista para contestarle. | `gen_leer.py:10920` |
| +760 | `G7_ON` | 1: una ronda de una línea de él está en curso. | `gen_leer.py:10395`, `:10399` |
| +768 | `G7_BUF` | Puntero a una sala de 1.024 bytes: la línea de él (se copian a lo sumo 1.000). | `gen_leer.py:9981`, `:6161` |
| +776 | `G7_LEN` | Bytes en `G7_BUF`. | `gen_leer.py:6161` |
| +784 | `G7_PEND` | 1: una línea espera en `G7_PBUF`. | `gen_leer.py:6153`, `:10361` |
| +792 | `G7_PBUF` | Puntero a 1.024 bytes: la línea que espera. | `gen_leer.py:9981` |
| +800 | `G7_PLEN` | Bytes de la línea que espera. | `gen_leer.py:6153` |
| +808 | `G7_ANS` | Puntero a la tabla de respuestas: 16 bytes por cosa `{inicio en el texto G9_AT, bytes}`; tamaño `16·K + 64`. 0: no hay juego de preguntas. | `gen_leer.py:9986`, `:9993-9998` |
| +816 | `G7_KT0` | `G3_KT` guardado durante la ronda de él. | `gen_leer.py:10390`, `:10399` |
| +824, +832 | `G7_R0A`, `G7_R0B` | Entrada 0 de `G6_ROW` guardada durante la ronda. | `gen_leer.py:10390`, `:10399` |
| +840 | `G7_PR` | La huella de frase de la última línea oída. | `gen_leer.py:10332` |
| +848 | `G7_ORD` | Rasguño de `g7_print`: número de orden de la palabra. | `gen_leer.py:10300`, `:10346` |
| +856 | `G7_AP` | Dirección del texto que la escuela muestra como respuesta. | `gen_leer.py:10378`, `:10403` |
| +864 | `G7_AL` | Sus bytes. | ídem |
| +872 | `G7_NOSE` | Los 5 bytes `no se`. | `gen_leer.py:10438` |
| +880 | `G7_LB` | Etiqueta `dialogos-r` (10 bytes; ocupa también los dos primeros de `_g7a`, +888, sin otro uso). | `gen_leer.py:9987` |
| +896 | `G7_HLB` | Etiqueta `huella-charla` (13 bytes; ocupa también `_g7b`, +904). | `gen_leer.py:10385` |
| +912..+983 | `G7_S` | Sus tres palabras más largas: tres ternas de qwords `{largo en letras, orden, pieza de 16 bits}`. | `gen_leer.py:1197`, `:10298-10299` |
| +984 | `G7_CB` | Puntero a 2.048 bytes: lo que se le da a la voz. | `gen_leer.py:9982`, `:6182-6183` |
| +992 | `G7_HINT` | Qué pasó con la línea ([§4.2](#42-valores-de-g7_hint)). | `gen_leer.py:1204` |
| +1000 | `GJ_LMISS` | Errores en la vuelta en curso de la primera pasada. | `gen_leer.py:1210`, `:10882`, `:10907` |
| +1008, +1016 | `GJ_RST`, `GJ_ROF` | Paso (coprimo con `K`) y comienzo de una vuelta de la racha en la prueba 5. | `gen_leer.py:1217`, `:10237-10248` |
| +1024 | `GJ_KN` | Cuántas cosas recorre la primera pasada. | `gen_leer.py:1223`, `gj_setkn` |
| +1032 | `G8_CTX` | Puntero: contexto de cada pregunta del repertorio, `K` huellas de frase (0: sin contexto). | `gen_leer.py:10014`, `:10018` |
| +1040 | `G8_PC` | Puntero: contexto de cada pregunta nunca practicada, `G3_KT` huellas. | `gen_leer.py:10015`, `:10019` |
| +1048 | `G8_PCTX` | Huella del contexto de la pregunta que se canta (0: la del repertorio, si tiene). | `gen_leer.py:10213`, `:10365` |
| +1056 | `G8_CZ` | Piezas del contexto que se canta (0: sin contexto). | `gen_leer.py:10272-10276` |
| +1064 | `G8_LB` | Etiqueta `dialogos-c` (10 bytes; ocupa también `_g8a`, +1072). | `gen_leer.py:10016` |
| +1080, +1088 | `G8_SB`, `G8_SL` | Rasguños: un texto y sus bytes guardados mientras se calcula otra huella o se compara otra respuesta. | `gen_leer.py:10364`, `:6250`, `:10511` |
| +1096..+1127 | | Sin uso. | |
| +1128 | `G9_TEACH` | 1: ella pidió que le enseñen (o que la corrijan); la próxima línea que no sea pregunta es la respuesta. | `gen_leer.py:10435`, `:10427` |
| +1136 | `G9_TBUF` | Puntero a 1.024 bytes: la línea de la que se pidió la respuesta. | `gen_leer.py:9982` |
| +1144 | `G9_TLEN` | Sus bytes. | `gen_leer.py:10435` |
| +1152 | `G9_LB` | Etiqueta `dialogos-vivos` (14 bytes; ocupa también `_g9a`, +1160). | `gen_leer.py:10526` |
| +1168 | `G9_CH` | Un byte para escribir: `=`, `|` o `\n`. | `gen_leer.py:10530-10535` |
| +1176..+1215 | `G9_ASK` | `¿me enseñás a contestar a eso?` en UTF-8: 33 bytes en un lugar de 40. | `gen_leer.py:9983-9985` |
| +1216, +1224 | `G9_TR`, `G9_TH` | `G3_TR` y `G3_TH` guardados durante la ronda de él (son los del control de esta vida). | `gen_leer.py:10391`, `:10400` |
| +1232 | `G9_MEM` | Puntero: lo enseñado en esta vida, entradas de 24 bytes `{huella de frase, bytes, puntero a su copia}`. | `gen_leer.py:10513-10525` |
| +1240 | `G9_MN` | Entradas en `G9_MEM`. | ídem |
| +1248 | `G9_MC` | Capacidad de `G9_MEM` (nace 16; se duplica). | `gen_leer.py:10514` |
| +1256 | `G9_LV` | 1: se está estudiando algo enseñado en el instante; su llegada no lleva control. | `gen_leer.py:10650`, `:10894` |
| +1264 | `G9_T` | La cosa de su clase (la primera con la misma respuesta), o la que se corrige; −1: ninguna. | `gen_leer.py:10543`, `:10553-10559` |
| +1272 | `G9_AT` | Puntero al texto de todas las respuestas (cada una terminada en `\n`). | `gen_leer.py:9990` |
| +1280 | `G9_AN` | Bytes usados del texto. | `gen_leer.py:9989`, `:10644` |
| +1288 | `G9_AC` | Capacidad del texto (se duplica, o crece a lo justo si duplicar no alcanza). | `gen_leer.py:10638-10641` |
| +1296 | `G9_QBUF` | Puntero: su última pregunta (una sala nueva por cada pregunta). | `gen_leer.py:10371` |
| +1304 | `G9_QLEN` | Sus bytes (0: todavía ninguna). | ídem |
| +1312 | `G9_QPR` | Su huella de frase. | ídem |
| +1320 | `G9_REPL` | 1: lo que se aprenda reemplaza la respuesta que tenía (corrección). | `gen_leer.py:10427`, `:6272` |
| +1328 | `G9_CB` | Puntero: el texto `¿qué tendría que contestar a «...»?`. | `gen_leer.py:10429` |
| +1336 | `G10_PB` | Puntero: los pasos de `pasos`, 24 bytes cada uno. | `gen_leer.py:10004` |
| +1344 | `G10_PN` | Cantidad de pasos. | `gen_leer.py:10005` |
| +1352 | `G10_WB` | Puntero: las piezas de 16 bits de **todas** las palabras de la última línea pasada por `g7_print`. | `gen_leer.py:10297`, `:10335` |
| +1360 | `G10_WN` | Cuántas. | ídem |
| +1368 | `G10_I` | Paso en curso. | `gen_leer.py:10671` |
| +1376 | `G10_SP` | Huella de frase con la entidad reemplazada. | `gen_leer.py:10687` |
| +1384, +1392 | `G10_BS`, `G10_BT` | Mejor cantidad de partes y su cosa. | `gen_leer.py:10687-10698` |
| +1400 | `G10_LB` | Etiqueta `pasos`. | `gen_leer.py:10001` |
| +1408 | `_g10a` | Rasguño de `g10_chain`: cosa que se compara. | `gen_leer.py:10687-10696` |
| +1416, +1424, +1432 | `G9_XA`, `G9_XL`, `G9_XC` | La respuesta que se aprende: dirección, bytes y su copia propia. | `gen_leer.py:10511`, `:10521` |
| +1440 | `G10_MB` | Puntero: las piezas de la mitad (`mitad`). 0: no hay. | `gen_leer.py:10010` |
| +1448 | `G10_MN` | Cuántas. | `gen_leer.py:10011` |
| +1456 | `G10_ML` | Etiqueta `mitad`. | `gen_leer.py:10007` |
| +1464..+1488 | `G11_B`, `G11_L`, `G11_P`, `G11_I` | Línea, bytes, huella guardados y posición del corte. | `gen_leer.py:10714` |
| +1496, +1504 | `G11_TL`, `G11_TR` | Cosa de la mitad izquierda y de la derecha. | `gen_leer.py:10718`, `:10720` |
| +1512 | `G11_AB` | Puntero: las dos respuestas juntas. | `gen_leer.py:10724` |
| +1520 | `G11_CL` | Bytes de lo que se le dio a la voz (`G7_CB`). | `gen_leer.py:6186` |
| +1528 | `BKC` | 1 durante la primera lectura del libro del tema (contar). | `gen_leer.py:6937-6938` |
| +1536 | `BKK` | Oraciones sobre su palabra contadas en el libro en curso. | `gen_leer.py:4919`, `:5059` |
| +1544 | `BKI` | `D_ID` al empezar el libro en curso. | `gen_leer.py:4919` |
| +1552 | `BKB` | El libro del tema: puntero a su entrada en la lista de libros (0: ninguno). | `gen_leer.py:5199` |
| +1560, +1568 | `BKBK`, `BKBL` | Su cuenta y sus líneas. | ídem |
| +1576 | `BKO` | 1 durante la segunda lectura: sólo el libro del tema. | `gen_leer.py:6944` |
| +1584 | `G7_QN` | Líneas de él dichas a la escuela, contadas. | `gen_leer.py:6160` |
| +1592 | `G7_QS` | `G7_QN` cuando se le dio una a la voz. | `gen_leer.py:6185` |

Los campos `BKC` a `BKO` los usa el paso `sigue` ([§11](#11-el-libro-del-tema-en-la-voz)), que en la charla por el
cubo corre en la voz (el proceso pensador, otra instancia del mismo programa) y, sin pensador listo, en el cuerpo; los
demás, sólo el cuerpo. Ver la observación 14 de [§15](#15-observaciones-de-verificación) sobre la sala del juez en ese
camino.

### 4.2 Valores de `G7_HINT`

| Valor | Significado | Quién lo pone | Qué hace `r_g7_show` | Qué hace `pnd_him` con lo que trae la voz |
|---|---|---|---|---|
| 0 | Nada pendiente. | `g7s_x` (`:6187`), `pnd_him` (`:6246`) | — | Se dice tal cual (`pnd_h0` → `pnd_h1`). |
| 1 | La escuela contestó. | `g7a_mh`, `g7a_m0`, `g7d_e`, `g9_tw1`, caminos de `g11_two` y `g10_chain` | Muestra; da a la voz su línea, un espacio y la respuesta. | Se dice sólo si `g7_share`; entonces respuesta de la escuela + espacio + voz. |
| 2 | La escuela no supo (`no se`). | `g7d_no` (`:10437`) | Muestra `no se`; da a la voz su línea sola. | Se dice tal cual. |
| 3 | Ella pidió algo o repite lo enseñado: la voz no participa. | `g7_ask` (`:10357`), `g9_ch0` (`:10433`), `pnd_him`/`pnd_nada` al mostrar `¿me enseñás?` | Muestra; no llama a la voz y vuelve `HINT` a 0. | — |
| 4 | No sabe; preguntó `¿me enseñás a contestar a eso?`. | `g9_ask0` (`:10436`) | Si la voz está libre, **no** muestra la pregunta y le da la línea sola; si no, la muestra. | `g9_judge`: pasa, se dice y se aprende; no pasa, se muestra la pregunta. |

"La voz está libre" es, en todo el capítulo: `PKID ≠ 0` (hay pensador), `PREADY ≠ 0` (ya nació), `PBUSY = 0` (no
está pensando) y `G7_CB ≠ 0` (`gen_leer.py:6168-6169`, `:6181`).

### 4.3 Salas pedidas

| Sala | Tamaño | Cuándo | Fuente |
|---|---|---|---|
| `G4_ROW` | `8·K + 64` | Al cargar la prueba 5; crece una palabra por cosa en `g9_grow`. | `gen_leer.py:9973`, `:10603-10611` |
| `G6_ROW` | `16·G3_KT + 64` | Al cargar. | `gen_leer.py:9974` |
| `G7_BUF`, `G7_PBUF`, `G9_TBUF` | 1.024 cada una | Al cargar. | `gen_leer.py:9981-9982` |
| `G7_CB` | 2.048 | Al cargar. | `gen_leer.py:9982` |
| `G7_ANS` | `16·K + 64`; crece 16 bytes por cosa | Al cargar; `g9_grow`. | `gen_leer.py:9986`, `:10613-10621` |
| `G9_AT` | tamaño de `dialogos-r` + 64; luego `G9_AC + 64` | Al cargar; al no entrar una respuesta, tanto al agregar una cosa como al corregir una que ya existía. | `gen_leer.py:9990`, `:10638-10641`, `:10544-10547` |
| Filas `GJ_SAY`, `GJ_WORD`, `GJ_HEARD`, `GJ_MISS` | `8·(K + 1) + 64` | En cada `g9_grow` que agrega una cosa: sala nueva, se copian las `K` palabras y la nueva queda en 0 (la anterior no se devuelve). | `gen_leer.py:10562-10601` |
| `G8_CTX`, `G8_PC` | `8·K + 64`, `8·G3_KT + 64` | Al cargar; `G8_CTX` crece en `g9_grow`. | `gen_leer.py:10014-10015`, `:10623-10631` |
| `G10_PB`, `G10_MB` | tamaño del archivo + 64 | Al cargar, si el archivo existe. | `gen_leer.py:10004`, `:10010` |
| `G10_WB` | `8·(G7_LEN + 8)` | **En cada llamada a `g7_print`.** | `gen_leer.py:10297` |
| `G9_QBUF` | `G7_LEN + 64` | Cada línea que termina en `?`. | `gen_leer.py:10371` |
| `G9_MEM` | `24·G9_MC + 64` | Al llenarse (16, 32, 64, ...). | `gen_leer.py:10516` |
| `G9_XC` | `G9_XL + 64` | Cada `g9_live`. | `gen_leer.py:10521` |
| `G9_CB` | `G9_QLEN + 34 + 3 + 64` | Cada corrección pedida. | `gen_leer.py:10429` |
| `G11_AB` | suma de las dos respuestas + 64 | Cada pregunta doble contestada. | `gen_leer.py:10724` |

Ninguna se devuelve; las que se piden por línea crecen con la charla ([§15](#15-observaciones-de-verificación)).

---

## 5. Archivos de la casa

Las etiquetas se guardan en disco con el nombre en hexadecimal de sus bytes, como todo archivo de la casa
([capítulo 08](08-luma-cuerpo-procesos-y-casa.md#8-formato-de-la-casa)). Todos los enteros son qwords little-endian.

### 5.1 `dialogos`

Escrito por `dialogos_juego.py:61`; leído por el cuerpo al cargar la prueba 5 (`gen_leer.py:9975-9979`).

| Desplazamiento | Tamaño | Contenido |
|---|---|---|
| 0 | `8·K` | La huella de frase de cada pregunta del repertorio, en su orden (la cosa `i` es la `i`-ésima). |
| `8·K` | `16·P` | Por cada pregunta nunca practicada: `{su huella de frase, la cosa que significa}`. |

`K` es la segunda palabra de `juego`; `P` (`G3_KT`) su palabra 22 (la vigesimotercera). El cuerpo lee exactamente
`8·K` y `16·P` bytes; no comprueba el tamaño del archivo.

### 5.2 `dialogos-r`

Escrito por `dialogos_juego.py:63-64`. Texto UTF-8: la respuesta de cada pregunta, en el orden de `dialogos`, cada una
terminada en un byte 10; los saltos de línea internos de una respuesta se reemplazan por un espacio al escribirla.
Sin tope de largo. El cuerpo (`gen_leer.py:9987-9998`) lo lee entero en `G9_AT` (`G9_AN = G9_AC =` su tamaño) y
recorre sus bytes: en cada byte 10 anota en `G7_ANS[i]` `{inicio, bytes sin el 10}` y pasa a la cosa `i + 1`, hasta `K`
cosas. Las respuestas que se aprenden en la vida se **anexan** a este texto en memoria (no al archivo).

### 5.3 `dialogos-c`

Escrito por `dialogos_juego.py:66-67`: `K` qwords con la huella de frase del contexto de cada pregunta (0: sin
contexto), seguidos de `P` qwords en 0 (las nunca practicadas no tienen contexto todavía). El contexto de una línea del
repertorio que empieza con `>` es la respuesta de la línea anterior. El cuerpo lee `8·K` bytes en `G8_CTX` y `8·P` en
`G8_PC` (`gen_leer.py:10013-10019`).

### 5.4 `dialogos-vivos`

Escrito por el cuerpo (`g9_live`, `gen_leer.py:10526-10535`): se abre (o se crea), se posiciona al final y se anexa, por
cada cosa aprendida:

```
[=]<línea de él>|<respuesta>\n
```

- `=` (byte 61) sólo si `G9_REPL = 1`: es una corrección.
- `<línea de él>`: los bytes de `G8_SB` (`G8_SL`), tal como los tipeó.
- `|` (124), la respuesta (`G9_XA`, `G9_XL` bytes) y `\n` (10).
- Nada se borra ni se reescribe: una respuesta mala se corrige con una línea nueva marcada `=`. Ejemplo real
  (versión 8.77): `=luma como estas?|Yo estoy bien, aprendiendo.`

Lo leen `estudio_dialogos.py` ([§6.2](#62-estudio_dialogospy-el-repertorio-por-tandas)) y `pasos_dialogos.py`
([§5.7](#57-pasos)). `luma.sh` vuelve a escribir el repertorio al nacer si `dialogos-vivos` es más nuevo que `dialogos`
(`luma.sh:58-64`).

### 5.5 `huella-charla`

8 bytes: la huella de frase de la última línea que fue a una ronda de la escuela. Se borra y se escribe de nuevo en
cada una (`g7a_m1`, `gen_leer.py:10383-10388`); no se escribe cuando la línea se contesta desde `G9_MEM` o por huella
igual. Ningún otro código del repositorio la lee (búsqueda de `huella-charla`: sólo el generador y `luma.jsm`
emitido).

### 5.6 `respuesta`, `pregunta` y `dialogo`

- `respuesta`: cuando la escuela muestra algo (`g7s_sh`, `gen_leer.py:6170-6177`) se borra y se escribe con
  exactamente los bytes mostrados (`G7_AP`, `G7_AL`), sin fin de línea. El pensador también la escribe al terminar
  ([capítulo 09, §3.4](09-luma-conversacion-y-respuesta.md#34-pensador--cuerpo)).
- `pregunta`: el buzón del pensador. `pna_send` (`gen_leer.py:6210-6214`) la borra y escribe lo que se le da a la voz
  (`G7_CB`), y avisa al pensador con `r_pens_say(1)`. El pensador la lee como si se la hubieran tipeado (`pz_q`,
  `gen_leer.py:6304-6309`).
- `dialogo`: la línea de él se escribe con `r_dlg_write(0)` (`vos: `) al llegar (`gen_leer.py:6151`, `:6156`).
  `r_g7_show` no llama a `r_dlg_write`: lo que contesta la escuela queda en `respuesta` y en pantalla, no en `dialogo`.

### 5.7 `pasos`

Escrito por `pasos_dialogos.py:44` en cada nacimiento (`luma.sh:68`), a partir de todos los lotes y de
`dialogos-vivos`. Entradas de 24 bytes `{palabra antes de la entidad, entidad, respuesta}`, cada una la pieza de 16
bits de esa palabra (en un qword). El cuerpo lo lee entero en `G10_PB` y toma `G10_PN = tamaño / 24`
(`gen_leer.py:10000-10006`).

Regla de `pasos_dialogos.py:15-34` (la de `razar/cardumen/encadena.jsm`; las entradas se juntan en `:38-42`: los
lotes en orden de nombre, sin el `>` inicial, y luego `dialogos-vivos` tal cual): para cada pregunta, cada palabra suya
(salvo la primera) que también está en su respuesta es una *entidad*; la *clase* es la pregunta con ese lugar vacío
(palabras de antes, palabras de después). Una clase es un **paso** si la dicen al menos dos entidades distintas
(una es memoria, dos son regla) y, entre las respuestas del mismo largo en palabras, fuera de los lugares donde está la
entidad, cambia exactamente un lugar de caso a caso: ése es donde está la respuesta. Por cada caso se emite
`{última palabra de antes, entidad, palabra de la respuesta en ese lugar}`.

### 5.8 `mitad`

Escrito por `mitad_dialogos.py` sólo si no existe (`luma.sh:66`). Cuenta las ocurrencias de cada palabra (`palabras()`
de `dialogos_juego`) en los archivos cuya etiqueta empieza con `elibro-` o es `charla-libros` o `dialogo`
(`mitad_dialogos.py:10-12`); toma las más dichas hasta que su suma alcanza la mitad del total, y escribe la pieza de 16
bits de cada una en un qword (`mitad_dialogos.py:13-17`). El cuerpo la lee en `G10_MB`, `G10_MN = tamaño / 8`
(`gen_leer.py:10007-10012`).

### 5.9 Palabras de `juego` que toca este capítulo

`juego` tiene 24 qwords ([capítulo 14, §4.1](14-juego-escuela-y-notas.md#41-juego)). Las que intervienen aquí:

| Palabra | Campo | Quién la escribe aquí |
|---|---|---|
| 0 | `GJ_ON` (5: preguntas) | `estudio_dialogos.py:37` |
| 1 | `GJ_K` | `estudio_dialogos.py:37` (cantidad de líneas del repertorio); el cuerpo la aumenta en cada cosa aprendida (`g9_grow`) y la guarda con `gj_save`. |
| 7 | `GJ_ARR` | Leída por `luma.sh:74`: distinta de 0, ya llegó alguna vez. |
| 10 | `GJ_DONE` | `luma.sh:71` la pone a 0 en cada nacimiento con modo 5 y `juego-memoria`. |
| 17 | `G3_PH` | `luma.sh:73-78`: 4 si `K` de `juego` ≤ `K` de `juego-memoria` y `GJ_ARR ≠ 0` (directo a las nunca vistas); si no, 0. |
| 18, 19 | `G3_TR`, `G3_TH` | `luma.sh:71`: a 0. |
| 20 | `G3_TA` | En modo 5, dónde empiezan las cosas nuevas ([§6.4](#64-primera-pasada-y-racha-en-la-prueba-5)). |
| 22 | `G3_KT` | `P`, preguntas nunca practicadas. |

### 5.10 Archivos que se escriben y nadie lee todavía

| Archivo | Escrito por | Estado |
|---|---|---|
| `indice-palabras`, `indice-raices`, `indice-frases`, `indice-oraciones`, `indice-familias`, `indice-libros`, `indice-huella` | `indice_libros.py` | Construido, no conectado ([§12](#12-el-índice-de-sus-libros-construido-no-conectado)). |
| `mecanismos` | `razar/cuerpo/mecanismos_dialogos.py` (versión 8.63; `mecanismos_dialogos.py:46-47`): pares `{pieza de una palabra que no está en el repertorio, pieza de su hermana de la misma raíz que sí está}` por un cambio de terminación que vale para dos raíces o más. **Excepción al formato general**: cada par son dos enteros de 32 bits (`struct "<2I"`, 8 bytes por par), ordenados por palabra. | Ningún código del cuerpo lo abre: `luma.sh` no lo nombra y en `gen_leer.py` la cadena `mecanism` sólo aparece en comentarios sin relación. |

---

## 6. Al nacer: el repertorio y la escuela lista

### 6.1 `dialogos_juego.py`: la huella de cada pregunta

`dialogos_juego.py <preguntas> <nunca_vistas> [casa]`:

1. `palabras(t)` (`:17-19`): minúsculas, descomposición NFD sin marcas combinantes, rachas de `[a-z0-9]`.
2. `huella(t)` (`:29-35`): las tres palabras más largas (en empate, la primera), en el orden en que aparecen; con menos
   de tres, se repiten (`[a, b]` → `[a, b, a]`; `[a]` → `[a, a, a]`). Huella de frase = `fnv16(p0) | fnv16(p1) << 16 |
   fnv16(p2) << 32`. Una pregunta sin palabras es un error.
3. **Clase por respuesta** (`:51-56`): si la respuesta de una pregunta (sin saltos de línea, recortada) ya la tenía una
   anterior, la parte 2 de la huella de la nueva se reemplaza por la parte 0 de la primera con esa respuesta:
   `h = (h AND 0xFFFFFFFF) | (h_primera AND 0xFFFF) << 32`. Dos preguntas que se contestan igual comparten así una
   pieza del piso de la escuela.
4. Las nunca vistas (`:57-60`): `pregunta nueva|pregunta practicada`; la practicada se busca por su lista de palabras.
5. Escribe `dialogos`, `dialogos-r`, `dialogos-c` ([§5.1](#51-dialogos)-[§5.3](#53-dialogos-c)).

### 6.2 `estudio_dialogos.py`: el repertorio por tandas

`estudio_dialogos.py <carpeta de lotes> <N> [casa]` (`:14-38`):

1. Junta las líneas con `|` de `lote-00.txt` a `lote-NN.txt`, en orden.
2. Lee `dialogos-vivos` si existe. Para cada línea: si empieza con `=` es una corrección (se quita el `=`). Se descarta
   si no tiene `|` o su pregunta no tiene palabras. Con la huella de frase de su pregunta:
   - si ya hay una pregunta con esa huella y **no** es corrección, se ignora (vale la primera);
   - si ya hay una y es corrección, se reemplaza la respuesta de esa línea (conservando su `>` si lo tenía);
   - si no hay, se agrega al final, con todos sus caracteres `>` quitados (`l.replace(">", "")`, también los de la
     respuesta).
3. Escribe el resultado en un archivo temporal y llama a `dialogos_juego.main` con `nunca-vistas.txt`.
4. En `juego`: palabra 0 ← 5, palabra 1 ← cantidad de líneas; el resto queda.

Lo llama `luma.sh:58-64` al nacer cuando `dialogos` existe y `dialogos-vivos` o algún lote es más nuevo que él, con
`N` = cantidad de lotes − 1.

### 6.3 Carga de la prueba 5 en el cuerpo

`gj_init` (`gen_leer.py:9928`) corre una vez por vida, sólo en el cuerpo (`PENS = 0`). Lee las 14 palabras de `GJ` y
las 10 de `G3` desde `juego`. El juego no se activa si `GJ_DONE ≠ 0`, `GJ_ON = 0`, `K = 0` o `K ≥ 256`
(`gen_leer.py:9932`). Cuando la vida sigue una partida guardada (`GJ_R ≠ 0`, modo distinto de 3) y su fase no era 0,
la fase pasa a 4 en modo 5 (a 2 en los demás) y se ponen a 0 `G3_TH` y `G6_PZ` (`gji_p5`, `gen_leer.py:9938-9940`):
la prueba 5 se pregunta de nuevo desde la primera, en la misma escuela.

`gj_rooms` (`gen_leer.py:9965`), en modo 5 (`:9971-10019`): pide `G4_ROW` y `G6_ROW` y lee `dialogos`; pide
`G7_BUF`, `G7_PBUF`, `G7_CB`, `G9_TBUF`; escribe `G9_ASK`; pide `G7_ANS`, lee `dialogos-r` y arma `G7_ANS`; lee
`pasos` y `mitad` si existen; pide y lee `dialogos-c`. Si falta `dialogos`, salta a `g4_no` antes de pedir `G7_ANS`,
que queda en 0: la charla va al pensador. Si falta `dialogos-r`, salta a `g4_no` con `G7_ANS` ya pedida y sin llenar,
y sin `G9_AT`; ese caso no se especifica más allá de esto.

**El repertorio crece** (`gro_ok`, `gen_leer.py:10045-10086`): si la vida sigue una partida (`G5_RES = 1`), se lee
`juego-memoria`. Su primer qword es la `K` de la memoria (`T1`). Si `T1 = 0`, la memoria no sirve (`gro_bad`). Si
`T1 < K`, el repertorio creció (`GJ_T2 ← 1`). Cada fila (`GJ_SAY`, `GJ_WORD`, `GJ_HEARD`, `GJ_MISS`) se lee entera
(`T1` palabras) y se copian `min(T1, K)` a su lugar; la tabla de lo oído y `GJ_PASS`, `GJ_PST`, `GJ_POF` se leen. Si
creció: `GJ_PASS`, `GJ_PST`, `GJ_POF`, `GJ_STREAK`, `GJ_ARR`, `G3_PH`, `G3_TR`, `G3_TH`, `GJ_FIX` ← 0 y `G3_TA ← T1`
(las cosas nuevas empiezan donde terminaba la memoria). Una memoria de más cosas que el juego también vuelve: entra
lo que cabe. Formato de `juego-memoria`: [capítulo 14, §4.4](14-juego-escuela-y-notas.md#44-juego-memoria).

### 6.4 Primera pasada y racha en la prueba 5

`gj_setkn` (`gen_leer.py:10087-10094`): en modo 5, `GJ_KN = K − G3_TA`; si eso es ≤ 0, `GJ_KN = K` y `G3_TA ← 0`.
En los demás modos, `GJ_KN = K`.

- **Primera pasada** (`gjf_pl`, `gen_leer.py:10218-10232`): al empezar cada vuelta (`GJ_PST = 0` o
  `GJ_PASS mod GJ_KN = 0`), `GJ_POF ← r_randmod(GJ_KN)` y `GJ_PST ← r_randmod(GJ_KN) + 1`; mientras
  `mcd(GJ_PST, GJ_KN) ≠ 1`, `GJ_PST += 1` (pasando de `GJ_KN` vuelve a 1). La cosa es
  `((GJ_PASS·GJ_PST + GJ_POF) mod GJ_KN) + G3_TA`: cada vuelta recorre exactamente una vez cada cosa nueva.
- Un acierto en la pasada suma `GJ_PASS`; un error suma `GJ_LMISS` (`gen_leer.py:10907`). Al cerrar una vuelta
  (`GJ_PASS mod GJ_KN = 0`), si `GJ_LMISS = 0` la pasada termina (`GJ_PASS ← 4·GJ_KN`); `GJ_LMISS` vuelve a 0 en
  todo cierre de vuelta (`gen_leer.py:10881-10883`).
- **En modo 5 esa vuelta perfecta es la llegada** (`gen_leer.py:10884-10886`): si `GJ_ARR = 0`, se salta a `gjr_arr`
  con `GJ_KN` rondas como prueba. No hay racha después.
- **La racha en modo 5** (`gjf_po`, `gen_leer.py:10233-10248`): vueltas en un orden de su suerte. Cuando
  `GJ_STREAK = 0` o `GJ_STREAK mod K = 0`, `GJ_ROF ← r_randmod(K)`, `GJ_RST ← r_randmod(K) + 1` ajustado a coprimo
  con `K`; la cosa es `(GJ_STREAK·GJ_RST + GJ_ROF) mod K`. Llega con `GJ_STREAK ≥ K` (en los demás modos, `4·K`;
  `gjr_kk`, `gen_leer.py:10889-10891`).

Lo que en el comentario de `gen_leer.py:1218-1220` figura como medido el 2026-12-12, lote 2: las preguntas que ya
sabía, 261 rondas sin un error; las nuevas, los 20 errores, y 16 de 34 acertadas a la primera vista. Por eso las
vueltas de la pasada recorren sólo lo nuevo.

### 6.5 La escuela de esta vida queda lista

Al llegar en modo 5 (`gjr_arr`, `gen_leer.py:10892-10899`), con `G3_KT ≠ 0`:

- si `G9_LV = 1` (estudio de algo enseñado): `G9_LV ← 0`, se guarda la memoria (`gj_mem`), `G3_PH ← 4`,
  `GJ_DONE ← 1`: sin control después;
- si no: se guarda la memoria, `G3_PH ← 4`, `G3_TR = G3_TH = G6_PZ ← 0`: empiezan las preguntas nunca practicadas,
  en la misma escuela, sin aprender.

En la fase 4 de modo 5 cada ronda canta la pregunta `G6_ROW[G3_TR]` por sus propias piezas (`gjf_p4`,
`gen_leer.py:10208-10213`), con su contexto si `G8_PC` lo tiene; Luma no aprende (`gjr_l`, `gen_leer.py:10824-10825`:
fase 4 y `G3_H = 0`) y la escuela tampoco (bit 16 de la orden 6, `gen_leer.py:10278`;
[capítulo 14, §5.3](14-juego-escuela-y-notas.md#53-orden-6-una-canción)). Cada ronda suma `G3_TR` y, si acertó,
`G3_TH`; con `G3_TR ≥ G3_KT`, `GJ_DONE ← 1` (`gen_leer.py:10853-10858`).

Al final de `gj_round` (`gjr_vs`, `gen_leer.py:10918-10928`): si `GJ_DONE = 1` y `GJ_ON = 5`, `G7_RDY ← 1`; si había
una ronda de él en curso (`G7_ON = 1`), `g7_done`. Luego, si `G7_RDY = 1`, no hay ronda de él y hay una línea
esperando (`G7_PEND = 1`), se le pasa a `g7_ask`. Se guarda `juego` (`gj_save`) y, con `GJ_DONE = 1`, `GJ_ON ← 0`.

En el arranque, `luma.sh:69-79` hace que una partida de modo 5 que ya llegó vaya directo a la fase 4: borra `GJ_DONE`,
`G3_TR`, `G3_TH`, y pone `G3_PH = 4` si la memoria cubre todas las preguntas del juego. Lo medido que justifica no
repasar, según el comentario de `luma.sh:48-50` (2026-12-12): en una escuela nueva, con su memoria, su racha de 120
tardó 123 rondas.

---

## 7. La línea de él hasta la escuela

### 7.1 La línea llega (`r_pens_ask`)

`gen_leer.py:6146-6163`. Con `G7_RDY = 1` (`pna_cr`, `:6154`):

1. Si `D_INL = 0`, nada.
2. `r_dlg_write(0, D_IN)`: `vos: <línea>` en `dialogo`.
3. `D_OUT ← D_IN` (la línea se muestra como suya hasta que ella conteste); `LG_RB ← 0` en la sala de gustos.
4. `pna_cs` (`:6159`): `G7_QN += 1`; `G7_BUF ← D_IN` (a lo sumo 1.000 bytes), `G7_LEN`; `g7_ask`.
5. `pna_cz` (`:6162`): `D_INL ← 0`; se pide redibujar.

Con `G7_RDY = 0` y `G7_ANS ≠ 0` (`:6151-6153`), el paso 2 y la copia `D_OUT ← D_IN` se hacen igual (pero **no**
`LG_RB ← 0`), y la línea se copia a `G7_PBUF` (`G7_PLEN`, `G7_PEND ← 1`) sin contar en `G7_QN`. Si `G7_PBUF = 0`, la
línea sólo se escribe y se muestra.

### 7.2 La huella de la línea (`g7_print`)

`gen_leer.py:10295-10348`. Entrada: `G7_BUF`, `G7_LEN`. Salida: `G7_PR` y `j0` (0 si la línea no tiene palabras).

1. Pide `G10_WB` de `8·(G7_LEN + 8)` bytes y pone `G10_WN ← 0`. Inicia las tres ternas de `G7_S` en
   `{0, 2^40, 0}` y `G7_ORD ← 0`.
2. Recorre los bytes:
   - `195` seguido de uno de los bytes de la tabla siguiente: es esa letra base. Cualquier otro par `195 xx` separa.
   - `A`-`Z`: se pasan a minúscula; `a`-`z` y `0`-`9`: letras. Todo otro byte (incluido cualquier byte ≥ 128 que no
     sea el `195` de arriba) separa.

     | Segundo byte | Letra | | Segundo byte | Letra |
     |---|---|---|---|---|
     | 161, 129, 160, 164 | `a` (á Á à ä) | | 179, 147, 178 | `o` (ó Ó ò) |
     | 169, 137, 168 | `e` (é É è) | | 186, 154, 188, 156 | `u` (ú Ú ü Ü) |
     | 173, 141 | `i` (í Í) | | 177, 145 | `n` (ñ Ñ) |

   - Cada letra: `h = ((h XOR c) · 16777619) AND 0xFFFFFFFF` con `h` inicial 2166136261; cuenta una letra.
3. Fin de palabra (`g7p_word`, `:10333`): pieza `p = (h XOR h >> 16) AND 0xFFFF`. Se anexa a `G10_WB`. Si su largo
   en letras es **estrictamente** mayor que el de alguna de las tres ternas (recorridas de la 0 a la 2), se inserta ahí
   desplazando las siguientes: en empate gana la que vino antes. `G7_ORD += 1`.
4. Al final, las tres ternas se ordenan por orden de aparición; las vacías (largo 0) toman la pieza de la primera.
   `G7_PR = p0 | p1 << 16 | p2 << 32`; si la primera terna está vacía, `G7_PR = 0`.

Es la misma huella que `dialogos_juego.huella` para todo texto cuyas letras sean ASCII o las de la tabla
([§15](#15-observaciones-de-verificación) señala dónde difieren).

### 7.3 `g7_ask`

`gen_leer.py:10349-10397`.

1. **Lo que ella pidió** (`:10351-10357`): si `G9_TEACH ≠ 0` y `G7_ON = 0`, `G9_TEACH ← 0`. Si la línea no termina
   en `?` (byte 63): si `G9_REPL ≠ 0`, `G7_PR ← G9_QPR` (la huella de su última pregunta); `g9_live(G9_TBUF, G7_BUF)`;
   `G9_REPL ← 0`; `G7_AP/G7_AL ←` la línea; `G7_HINT ← 3`; `r_g7_show`. Si termina en `?`, sigue como pregunta nueva.
2. **Espera** (`g7a_t0`, `:10358-10361`): si `G7_ON = 1`, la línea se copia a `G7_PBUF`, `G7_PEND ← 1` y termina.
3. **Contexto** (`g7a_go`, `:10362-10366`): `G8_PCTX ← 0`; si `G7_AL ≠ 0`, se calcula `g7_print` sobre lo último que
   mostró la escuela (`G7_AP`, `G7_AL`) y su huella queda en `G8_PCTX`. Luego se restituye la línea en `G7_BUF`.
4. **Huella** (`g7a_pr`, `:10367-10368`): `g7_print`; si da 0, `g7d_no` (`no se`).
5. **Su última pregunta** (`:10369-10371`): si la línea termina en `?`, se copia a una sala nueva `G9_QBUF`, con
   `G9_QLEN` y `G9_QPR ← G7_PR`.
6. **Lo enseñado en esta vida** (`:10373-10378`): `G9_MEM` se recorre de la última entrada a la primera; la primera
   con `huella = G7_PR` da `G7_AP ← puntero`, `G7_AL ← bytes`, `G7_HINT ← 1`, `r_g7_show`.
7. **La pregunta que sabe** (`g7a_m0`, `:10379-10382`): `g11_find(G7_PR)`; si hay una cosa con esa huella y su
   respuesta tiene bytes, `G7_AP ← G9_AT + inicio`, `G7_AL`, `G7_HINT ← 1`, `r_g7_show`.
8. **A la escuela** (`g7a_m1`, `:10383-10395`): escribe `huella-charla`. Guarda `G6_ROW[0]` (`G7_R0A`, `G7_R0B`),
   `G3_KT` (`G7_KT0`), `G3_TR` y `G3_TH` (`G9_TR`, `G9_TH`). Pone `G6_ROW[0] ← {G7_PR, 0}`, `G3_KT ← 1`, y a 0
   `G3_TR`, `G3_TH`, `G6_PZ`, `GJ_DONE`, `GJ_ST`; `G3_PH ← 4`, `GJ_ON ← 5`, `G7_ON ← 1`.

### 7.4 La ronda

La ronda es una ronda común de la fase 4 de la prueba 5 sobre una sola pregunta nunca practicada, la de él
([§6.5](#65-la-escuela-de-esta-vida-queda-lista); [capítulo 14, §7](14-juego-escuela-y-notas.md#7-el-juego-gj)):

- `gjf_p4` toma `G6_ROW[0]`: `GJ_M ← 0`, `G6_PZ ← gj_piezas(G7_PR)`; con `G7_ON = 1` no toca `G8_PCTX`
  (`gen_leer.py:10211-10213`).
- `gj_sing` (`gen_leer.py:10268-10293`): si `G8_PCTX ≠ 0`, `G8_CZ ← gj_piezas(G8_PCTX)` y la orden 6 lleva dos
  saludos (`(2 << 8) | 6`): primero el contexto (lo último que mostró la escuela), después la línea. Si
  `G8_PCTX = 0`, `gj_sing` toma el contexto del repertorio de la cosa `GJ_M` (`G8_CTX[GJ_M]`, `:10272`); en la ronda
  de él `GJ_M = 0`, así que se consulta el contexto de la primera pregunta del repertorio, que siempre es 0 (un `>` en
  la primera línea no tiene línea anterior, `dialogos_juego.py:44`): en la práctica va un solo saludo. En fase 4 con `G3_H = 0`, bit 16: la escuela no aprende (`:10278`).
- `gj_round` adivina la cosa (`GJ_BEST`) por la parte de lo oído de cada una ([capítulo 14,
  §7.7](14-juego-escuela-y-notas.md#77-adivinar-y-aprender-gj_round)); si ninguna puntúa, `GJ_BEST` es una cosa al azar
  (`gen_leer.py:10823`). No aprende. Anexa su ronda a `juego-rondas` como cualquier otra. Con `G3_TR ≥ G3_KT = 1`,
  `GJ_DONE ← 1` y se llama a `g7_done` (`gen_leer.py:10921`).

### 7.5 `g7_done`

`gen_leer.py:10398-10444`.

1. `G7_ON ← 0`; se restituyen `G6_ROW[0]`, `G3_KT`, `G3_TR`, `G3_TH`; `gj_save`.
2. Si `GJ_NF = 0` (no se oyó ninguna nota), `G7_ANS = 0` o `GJ_BEST < 0`: `g7d_no`. Si no, `G7_AP/G7_AL ←` la
   respuesta de `GJ_BEST`; si tiene 0 bytes, `g7d_no`. `G7_HINT ← 1`.
3. Si `G4_ROW[GJ_BEST] = G7_PR`: `g9_ex0`.
4. **Lo más hondo primero** (`:10406-10407`): si `g11_two`, `G7_HINT ← 1`, `g9_live(línea, las dos respuestas)`,
   `g7d_s`.
5. `g9_tw1` (`:10408-10414`): se vuelve a poner la respuesta de `GJ_BEST`; `j5 ← parts_shared(G7_PR,
   G4_ROW[GJ_BEST])`; si `j5 ≥ 2`, `g9_ex0`; si no, `g9_ask`.
6. `g9_ex0` (`:10415-10416`): `g9_live(línea, G7_AP)`; `g7d_s`.
7. `g9_ask` (`:10417-10419`): `g11_two` otra vez; si contesta, como en 4.
8. `g9_tw0` (`:10420-10423`): si `g10_chain`, `G7_AP/G7_AL ←` respuesta de `G10_BT`, `G7_HINT ← 1`, `g9_live`,
   `g7d_s`.
9. `g9_ch0` (`:10424-10433`): si la línea **no** termina en `?` y `G9_QLEN ≠ 0`: corrección
   ([§9.2](#92-la-corrección)).
10. `g9_ask0` (`:10434-10436`): `G9_TBUF ← la línea`, `G9_TEACH ← 1`, `G7_AP ← G9_ASK` (33 bytes), `G7_HINT ← 4`.
11. `g7d_no` (`:10437-10438`): `G7_NOSE ← "no se"`, `G7_AP ←` su dirección, `G7_AL ← 5`, `G7_HINT ← 2`.
12. `g7d_s` (`:10439-10444`): `r_g7_show`; si `G7_PEND = 1`, `G7_PEND ← 0`, la línea de `G7_PBUF` pasa a `G7_BUF` y
    se salta a `g7_ask`.

---

## 8. Clase, encadenar y preguntas dobles

### 8.1 Partes compartidas y la mitad

- `g10_hf` (`gen_leer.py:10654-10661`): `j13 = 1` si la pieza `j3` está en `G10_MB` (búsqueda lineal); si no hay
  `mitad`, nunca.
- `parts_shared` ([§1.3](#13-tres-huellas-de-palabra)) excluye las partes de la primera huella que son de la mitad: "lo
  que se dice en todos lados no dice nada de nadie" (la nitidez de Razar). El caso que lo motivó, según el comentario de
  `gen_leer.py:1277-1279`: *donde* estaba en su pregunta y en una línea sobre Nazaret, y no decía nada de ninguna.

### 8.2 La clase de lo más próximo

La conjetura de la escuela es la pregunta conocida más próxima a la línea. Si la línea comparte con ella **dos partes
o más** que no sean de la mitad, es de su clase: se contesta con esa respuesta y la línea entra al repertorio
(`g9_live`). La comparación es entre palabras (piezas de la huella), no entre lugares del piso de la escuela (commit
61b0882). Umbral de dos: **criterio** derivado de la regla de los lugares (dos lugares compartidos, una clase), no de
una medición.

### 8.3 Preguntas dobles (`g11_two`)

`gen_leer.py:10713-10734`. No hay palabra que las una: la línea se corta en cada espacio (byte 32), de izquierda a
derecha, desde la posición 1. En cada corte:

1. Mitad izquierda `[0, i)`: `g7_print`; si tiene palabras y `g11_find` da una cosa, `G11_TL`.
2. Mitad derecha `[i+1, L)`: igual, `G11_TR`.
3. Si ambas existen y son distintas: `G11_AB ←` respuesta de `TL` + espacio + respuesta de `TR`; se restituyen
   `G7_BUF`, `G7_LEN`, `G7_PR`; `G7_AP/G7_AL ← G11_AB`; `j0 = 1`.

El primer corte que funciona gana. Sin ninguno, se restituyen la línea y su huella; `j0 = 0`. `g11_find`
(`gen_leer.py:10705-10712`) busca huella igual en `G4_ROW[0..K)`, la primera.

### 8.4 Encadenar (`g10_chain`)

`gen_leer.py:10670-10704`. Sin pasos, `j0 = 0`. Para cada paso `i` de `G10_PB` (`{a, e, r}`):

1. Si `a` y `e` están entre las piezas de `G10_WB` (`g10_has`, `:10662-10669`): `G10_SP ←` la huella de la línea con
   cada parte igual a `e` reemplazada por `r` (la respuesta de un paso es la entidad del siguiente).
2. Para cada cosa `t < K`: si `G4_ROW[t] = G10_SP`, es ésa (`G10_BS ← 3`, `G10_BT ← t`, fin de la búsqueda); si no,
   `parts_shared(G10_SP, G4_ROW[t])`, y la mayor estrictamente queda (`G10_BS`, `G10_BT`; en empate, la primera).
3. Si `G10_BS ≥ 2`: `j0 = 1` con `G10_BT`. Si no, el paso siguiente.

El ejemplo de diseño (comentario de `gen_leer.py:1268-1273`): si sabe que su papá es el usuario y que el usuario vive
en Junín, a "¿dónde vive tu papá?" debería saberlo. Medido el 2026-12-12 ([§16](#16-lo-medido)): "¿De dónde es tu
papá?" → "Nico es de Junín, Mendoza, Argentina.", por su cubo, encadenando. Ver la observación sobre `G10_WB` en
[§15](#15-observaciones-de-verificación).

---

## 9. Lo que él enseña y corrige

### 9.1 Pedir que le enseñe

Cuando nada de lo anterior contesta, `g9_ask0` deja `G9_TBUF` con la línea y `G9_TEACH = 1`, y muestra (o difiere,
[§10.1](#101-r_g7_show)) `¿me enseñás a contestar a eso?`. La próxima línea de él que llegue a `g7_ask` sin la escuela
cantando:

- termina en `?`: es otra pregunta; `G9_TEACH` ya quedó en 0 y lo pedido se abandona;
- no termina en `?`: es la respuesta. `g9_live(G9_TBUF, la línea)`; se muestra la línea misma (`G7_HINT = 3`) y la voz
  no se llama.

`G9_TEACH` vale 1 desde `g9_ask0`, aun mientras la pregunta está diferida esperando a la voz: una línea que no sea
pregunta tipeada en ese intervalo se toma como la respuesta.

### 9.2 La corrección

`g9_ch0` (`gen_leer.py:10424-10433`). Una línea que la escuela no sabe, que no termina en `?`, cuando ya hubo una
pregunta (`G9_QLEN ≠ 0`), habla de su última respuesta:

1. `G9_TBUF ← G9_QBUF` (su última pregunta); `G9_TEACH ← 1`; `G9_REPL ← 1`.
2. `G9_CB ←` `¿qué tendría que contestar a «` (34 bytes) + su última pregunta + `»?` (3 bytes); se muestra con
   `G7_HINT = 3`.
3. Lo que él conteste se aprende como respuesta de esa pregunta, con `G7_PR ← G9_QPR` y la marca `=` en
   `dialogos-vivos`, y reemplaza la respuesta en memoria ([§9.4](#94-estudiar-en-el-instante-g9_grow)).

El caso que lo motivó (comentario de `gen_leer.py:1262-1266`): "eso está mal" se había aprendido como una pregunta.

### 9.3 `g9_live`

`gen_leer.py:10510-10537`. Entrada: `j2`, `j3` la línea; `j4`, `j5` la respuesta. Usa la huella vigente en `G7_PR`.

1. `G8_SB/G8_SL ←` línea; `G9_XA/G9_XL ←` respuesta.
2. Si `G9_MN ≥ G9_MC`: `G9_MC ← 2·G9_MC` (16 si era 0); sala nueva de `24·G9_MC + 64`; se copian las entradas.
3. `G9_XC ←` copia propia de la respuesta; entrada `G9_MEM[G9_MN] ← {G7_PR, G9_XL, G9_XC}`; `G9_MN += 1`.
4. Anexa a `dialogos-vivos` ([§5.4](#54-dialogos-vivos)).
5. `g9_grow`.

### 9.4 Estudiar en el instante (`g9_grow`)

`gen_leer.py:10538-10652`. Requiere `G4_ROW ≠ 0` y `G7_PR ≠ 0`.

1. **Huella que ya tiene** (`:10540-10551`): si alguna `G4_ROW[t] = G7_PR`:
   - sin `G9_REPL`, nada más (no se agrega dos veces);
   - con `G9_REPL`, `G9_T ← t`; la respuesta nueva se anexa al texto `G9_AT` (duplicando la sala si no entra) seguida
     de un 10, y `G7_ANS[t] ← {inicio, bytes}`. La escuela no vuelve a estudiar: la pregunta ya era una cosa.
2. **Su clase** (`g9g_k`, `:10552-10561`): `G9_T ←` la primera cosa cuya respuesta tiene los mismos bytes que la nueva;
   −1 si ninguna.
3. **Una cosa más** (`g9g_g`, `:10562-10632`): `GJ_SAY`, `GJ_WORD`, `GJ_HEARD`, `GJ_MISS`, `G4_ROW`, `G7_ANS` y
   `G8_CTX` se copian a salas de una cosa más, con la nueva a 0.
4. **Su huella** (`:10633-10636`): si `G9_T ≥ 0`, `huella = (G7_PR AND 0xFFFFFFFF) | (G4_ROW[G9_T] AND 0xFFFF) << 32`
   (la regla de `dialogos_juego.py`, [§6.1](#61-dialogos_juegopy-la-huella-de-cada-pregunta)); `G4_ROW[K] ←` huella.
5. **Su respuesta** (`:10637-10644`): se anexa a `G9_AT` con un 10; `G7_ANS[K] ← {inicio, bytes}`.
6. **A estudiar** (`:10645-10650`): `G3_TA ← K`; `K += 1`; `GJ_ON ← 5`; `gj_setkn` (`GJ_KN = 1`); a 0 `GJ_PASS`,
   `GJ_PST`, `GJ_POF`, `GJ_LMISS`, `GJ_STREAK`, `GJ_ARR`, `GJ_DONE`, `G7_RDY`, `G3_PH`, `GJ_ST`, `GJ_FIX`, `G6_PZ`,
   `G8_PCTX`; `G9_LV ← 1`.

Desde ahí el juego vuelve a jugar con la cosa nueva sola en la primera pasada; la primera vuelta sin error es la
llegada, sin control ([§6.5](#65-la-escuela-de-esta-vida-queda-lista)). Mientras tanto `G7_RDY = 0` y las líneas
esperan ([§3.1](#31-precondiciones)). `K` crece así sin tope en esta vida, pero una `K` de 256 o más apaga el juego al
nacer ([§6.3](#63-carga-de-la-prueba-5-en-el-cuerpo)).

### 9.5 Lo que queda para la vida siguiente

En la vida siguiente, `luma.sh` vuelve a escribir el repertorio con `dialogos-vivos` si cambió
([§6.2](#62-estudio_dialogospy-el-repertorio-por-tandas)), y `gro_ok` lleva la memoria a su lugar; las cosas nuevas se
estudian desde la primera pasada. `G9_MEM` no se guarda: es de la vida.

---

## 10. Lo que se muestra y lo que se le da a la voz

### 10.1 `r_g7_show`

`gen_leer.py:6164-6188`.

1. **Primero sus libros** (`:6168-6169`): si `G7_HINT = 4` y la voz está libre, no se muestra nada y se salta a 3.
2. **Mostrar** (`g7s_sh`, `:6170-6177`): `D_OUT ← G7_AP` (hasta 1.000 bytes), `D_OUTL`; `LG_RB ← 0`; redibujar;
   `respuesta` se borra y se escribe con `G7_AP`, `G7_AL`.
3. **La brújula** (`g7s_r`, `:6178-6186`): si `G7_HINT = 3`, fin (`G7_HINT ← 0`). Si la voz no está libre, fin
   (`G7_HINT ← 0`). Si no: `G7_CB ← G7_BUF`; si `G7_HINT = 1`, se agrega un espacio y `G7_AP` (hasta 2.000 bytes en
   total). `G7_QS ← G7_QN`; `G11_CL ←` bytes; `pna_send(G7_CB)`. `G7_HINT` queda como estaba, para `pnd_him`.

Sin pensador (`PKID = 0`), la pregunta `¿me enseñás...?` se muestra en el acto.

### 10.2 La voz después de la escuela (`pnd_him`)

`r_pens_done` (`gen_leer.py:6229-6239`) lee `respuesta` (hasta 1.000 bytes en `D_C`, `T0` bytes). Si no leyó nada,
`pnd_nada`. Si el pensador estaba estudiando (`PTASK = 2`), lo leído va a su flujo y no se muestra. Si no,
`pnd_him` (`:6240`):

1. **Tardía** (`:6244`): si `G7_QN ≠ G7_QS`, no se muestra ([§10.3](#103-la-respuesta-tardía)).
2. `G7_HINT = 0` → `pnd_h0`. Si no, `G7_HINT ← 0`. Con 4 → `pnd_h0` sin tocar `G9_TEACH`. Con otro valor,
   `G9_TEACH ← 0`; con 2 (o 3) → `pnd_h0`.
3. **Con 1, la brújula entera** (`:6248-6255`): se llama a `g7_share` contra lo que se le dio a la voz (`G7_CB`,
   `G11_CL`: la línea de él y la respuesta de la escuela). Si no comparte, no se dice nada (`pnd_r`). Si comparte,
   `D_OUT ←` respuesta de la escuela + espacio + lo que trajo la voz, y se salta a `pnd_hs`.
4. `pnd_h0` (`:6256-6266`): si `G9_TEACH = 0` → `pnd_h1`. Si no (`G7_HINT` era 4, o era 0 con un pedido de
   enseñanza todavía pendiente: con 1, 2 o 3 el paso 2 ya puso `G9_TEACH ← 0`), **el juez**: `g9_judge(D_C, T0)`. Si no
   pasa: `G7_AP ← G9_ASK`, `G7_HINT ← 3`, `r_g7_show` (se muestra `¿me enseñás...?`, y lo enseñado después se aprende
   como en [§9.1](#91-pedir-que-le-enseñe)).
5. `pnd_hj` (`:6267-6272`): pasa. `G9_TEACH ← 0`; `g9_live(G9_TBUF, lo que trajo la voz)`: la escuela lo aprende
   como si él lo hubiera enseñado. `G9_TEACH ← 1`, `G9_REPL ← 1`: ella preguntó, así que la última palabra es de él;
   si lo próximo que escribe no es pregunta, reemplaza lo aprendido.
6. `pnd_h1` (`:6273-6277`): si lo traído es idéntico a lo que ya se muestra, nada; si no, `D_OUT ←` lo traído.
7. `pnd_hs` (`:6281-6286`): `r_mus_sing` (que con `G7_RDY = 1` no canta, [§10.6](#106-pantalla-y-canto)); redibujar.

`pnd_nada` (`:6287-6290`): si no se estaba estudiando y `G7_HINT = 4`, se muestra `¿me enseñás a contestar a eso?` con
`G7_HINT = 3`.

### 10.3 La respuesta tardía

`G7_QN` cuenta las líneas que `pna_cs` manda a la escuela; `G7_QS` guarda `G7_QN` en el momento en que se le da una a
la voz. Si cuando la voz contesta hay una línea más nueva (`G7_QN ≠ G7_QS`), lo que contesta no se muestra ni se
aprende. El caso que lo motivó (2026-12-12): la respuesta de la voz a los peces llegó cuando ya se había preguntado por
los mamíferos y se mostró como respuesta a eso.

### 10.4 La brújula (`g7_share`)

`gen_leer.py:10445-10495`. Entrada: `j2`, `j3` lo que trae la voz; compara contra `G7_AP`, `G7_AL`. Devuelve
`j0 = 1` si lo traído contiene una palabra de ese texto:

1. Una palabra es una racha de bytes que son letras ASCII o ≥ 128 (los dígitos separan); su largo se mide en **bytes**
   y debe ser ≥ 4.
2. Si hay `mitad` y la pieza de 16 bits sobre sus bytes crudos ([§1.3](#13-tres-huellas-de-palabra)) está en ella, se
   pasa a la palabra siguiente.
3. Se busca la palabra en el texto de referencia en cualquier posición donde el byte anterior no sea letra (o sea el
   inicio) y el byte siguiente a la coincidencia no sea letra (o sea el fin); la comparación pasa `A`-`Z` a minúscula y
   compara los demás bytes tal cual.

### 10.5 El juez de lo aprendido (`g9_judge`)

`gen_leer.py:10496-10509`, desde la versión 8.77. Lo que trae la voz cuando la escuela no sabía se dice y se aprende
sólo si habla de lo que se preguntó. Antes (versión 8.63) se aprendía todo; a "luma como estas?" la voz trajo un
párrafo de su diario (una cita de Santa Catalina de Siena) y la escuela lo guardó como respuesta.

1. `r_dlg_words(G9_TBUF, G9_TLEN)`: las palabras de la línea de él de 4 letras o más, sin repetir, en `D_WORDS`
   (huellas de 64 bits; [capítulo 09, §6.1](09-luma-conversacion-y-respuesta.md#61-r_dlg_words)).
2. `dh_half`: actualiza el umbral de la mitad `HF_T`
   ([capítulo 09, §20.1](09-luma-conversacion-y-respuesta.md#201-dh_wl-y-dh_half)).
3. Recorre lo que trae la voz con `bw_word` desde `BP = j2` hasta `BE = j2 + j3`: cada palabra de 4 letras o más cuya
   huella esté en `D_WORDS` y cuyas líneas (`dh_wl`) sean menos que `HF_T` (no es de la mitad) da `j0 = 1`.
4. Si no hay ninguna, `j0 = 0`.

Las palabras se comparan por sus letras base, sin tildes, como las lee ella. La regla es la misma de la brújula
(`g7_share`: una palabra de lo preguntado que no es de la mitad) aplicada al camino de la ayuda mutua, que antes no
pasaba por ella. Corolarios declarados en la nota de la versión 8.77: no distingue lo verdadero de lo falso (el Nilo
para "¿qué son los peces?" comparte *peces* y pasaría), y un saludo que la voz conteste bien con otras palabras
(*estoy* por *estás*) termina en `¿me enseñás?`.

### 10.6 Pantalla y canto

- Con `G7_RDY = 1` y una línea en `G7_BUF`, la primera fila del panel muestra esa línea en dorado (240, 196, 96) y la
  respuesta empieza en la fila siguiente (`r_dlg_draw`, `gen_leer.py:9618-9624`; `r_dlg_panel`, `:11183-11188`).
- `r_mus_sing` no canta nada mientras `G7_RDY = 1` (`gen_leer.py:9795-9796`): la escuela suena toda la vida como la
  recuerda. Consecuencia declarada en el comentario de `gen_leer.py:1192-1193`: en su habitación no suena el canto
  suave de cada respuesta.
- La pensadora no se despierta para él: sigue con su estudio y su lluvia (comentario de `gen_leer.py:1191`).

---

## 11. El libro del tema (en la voz)

Lo que la escuela no sabe lo busca la voz: el pensador recibe la línea por `pregunta` y la procesa como en el
[capítulo 09](09-luma-conversacion-y-respuesta.md#10-el-paso-sigue-y-el-orden-de-fuentes). Este capítulo especifica lo
que cambió en la parte de los libros.

### 11.1 Dónde entra

El paso `sigue` (`wys_sigue`, `gen_leer.py:6848`) busca primero en la charla y en las costumbres; cuando lo que él
pregunta no está cubierto y `CNB = 2`, llega a `wysg_pt` (`gen_leer.py:6887`). Allí:

1. Crea `EXR` si hace falta (`:6894`).
2. `wysg_pa` (`:6895`) salta (`:6899`) directamente a `wysg_ph0` (`:6928`): **el Libro y el corazón ya no contestan
   primero**.
   Su código sigue emitido (`:6900-6927`) pero no se llama (comentario: "Kept, not called"; razón declarada, 2026-12-07:
   orientan, no contestan).
3. `wysg_ph0` limpia el área `PL_*` y sigue en `wysg_pzd`.

### 11.2 Primera lectura: contar (`BKC = 1`)

`wysg_pzd` (`gen_leer.py:6932-6939`): `BKB = BKBK = BKBL ← 0`; `BKC ← 1`; `EXN ← 0`; `D_MODE ← 0`;
`r_dlg_answer` sobre sus libros; `BKC ← 0`; `BFOR ← 0`.

En esa lectura, por cada libro:

- Al abrirlo (`gen_leer.py:4913-4919`): `BKK ← 0`, `BKI ← D_ID` (contador de líneas, que sólo crece; cada línea leída
  lo incrementa en `dan_line`, `:4924`).
- Cada **oración sobre su palabra** que pasa las condiciones del
  [capítulo 09, §12.3](09-luma-conversacion-y-respuesta.md#123-oración-sobre-la-palabra) (la palabra es la primera
  que cuenta, termina en `.`, `?` o `!`, al menos dos rachas de 4 letras, menos de 480 bytes; `dan_he`,
  `gen_leer.py:5056-5057`) se **cuenta** en `BKK` y no se guarda (`gen_leer.py:5058-5059`).
- Al cerrar el libro (`dan_free`, `gen_leer.py:5190-5199`), con `k = BKK` y `L = D_ID − BKI` (sus líneas):
  - nada, si `BKC = 0`, `k < 2` o `L = 0`;
  - si no hay libro elegido (`BKB = 0`), o `k·BKBL > BKBK·L` (estrictamente: su proporción de oraciones sobre la
    palabra supera a la del elegido), **`dbk_set`**: `BKBK ← k`, `BKBL ← L`, `BKB ←` la entrada del libro (`D_LI`).
  - En empate queda el que se leyó primero.

Dos como mínimo es la regla del hueco: una oración es suerte, dos ya la dicen (**criterio**, no medición). La regla
compara pesos relativos al tamaño de cada libro, no cuentas absolutas.

### 11.3 Segunda lectura: sólo el libro del tema (`BKO = 1`)

Si `BKB = 0`, `wysg_pz1`. Si no (`gen_leer.py:6940-6945`): limpia `PL_*`; `EXN ← 0`; `BKO ← 1`; `r_dlg_answer`;
`BKO ← 0`. En la lectura, `dan_ohx` (`gen_leer.py:4872-4874`): con `BKO = 1`, todo libro cuya entrada no sea `BKB` se
salta (`dan_n`), y ése se lee sin las demás condiciones de rama (`dan_obz`). Sus oraciones sobre la palabra se guardan
como ejemplos, hasta seis (`EXN < 6` antes de guardar, `dd_hq`, `gen_leer.py:5023`). Si `EXN ≠ 0`, `wysg_pd`; si
la segunda lectura no guardó ninguna (`EXN = 0`), se sigue de largo a `wysg_pz1` (`:6945-6946`): una tercera lectura,
de todos sus libros.

### 11.4 Sin libro del tema

`wysg_pz1` (`gen_leer.py:6946-6956`): limpia `PL_*`, `EXN ← 0`, `r_dlg_answer` sobre todos sus libros como antes, y
`wysg_pd`. Las lecturas de lugares, regla y pistas que seguían (`:6957-6983`) siguen emitidas y no se alcanzan
(salto incondicional en `:6956`).

### 11.5 Dichas tal cual (`wysg_pd`)

`gen_leer.py:6984-6996`: si `EXN = 0`, `wysg_pw` (no hay respuesta de libros). Si no, `CNB ← 5` y `r_canto`. En
`r_canto` (`gen_leer.py:11408-11410`):

| `CNB` al entrar | Camino | Resultado |
|---|---|---|
| 5 (dichas tal cual) | `CNB ← 1`; `rc_no` | La oración no dicha cuya línea tiene menos palabras que él no dijo (con líneas vacías, todas empatan: la primera no dicha, en orden de lectura). "No dicha" = no está en la ventana de la charla que lee `r_canto` (`rc_said`). Si ya dijo todas, una al azar entre ellas (`rc_md` → `rc_lk`, `gen_leer.py:11522-11525`). |
| 3 (tejidas) | `CNB ← 1`; `rc_song` | El canto de su escuela con regla de dos ([capítulo 09, §11.6](09-luma-conversacion-y-respuesta.md#116-canto-y-regla-de-dos)). Ya no se llama desde `wysg_pd`. |

Si `r_canto` contesta: `CNB ← 0`, `RD2 ← 0x7711` (no se imagina encima), `WY_ST ← 9`, `LG_FL ← 0`, `wyg_ok`.

Historia del interruptor, según los comentarios de `gen_leer.py:6985-6992`: el 2026-12-02 todos los libros pasaron a
decir sus oraciones como el Libro (`CNB 5`); el 2026-12-07 volvieron a tejerse (`CNB 3`, "que teja sus respuestas, no
que dé una respuesta conocida"); el 2026-12-12 volvieron a decirse tal cual ("sí, tal cual").

### 11.6 Primero busca, después pregunta

Con `G7_HINT = 4` y la voz libre, el cuerpo no muestra `¿me enseñás?` hasta que la voz contesta
([§10.1](#101-r_g7_show)); lo muestra si la voz no trae nada (`pnd_nada`) o si lo que trae no pasa el juez. Medido el
2026-12-12: a "¿qué es la fotosíntesis?", que el cubo no sabía, contestó su libro de botánica en unos segundos
([§16](#16-lo-medido)).

---

## 12. El índice de sus libros (construido, no conectado)

`indice_libros.py <casa> [piezas]` (versión 8.63). Arma un índice de todos sus libros (`libro` y `elibro-*`) por
familias de palabras, para que algún día una pregunta no tenga que leer todos sus libros (49 MB según la nota de la
versión). **Ningún código del cuerpo, del pensador ni de `luma.sh` lo lee ni lo llama** (búsqueda de `indice-` e
`indice_libros` en `razar/`).

1. **Se rehace sólo si cambió un libro** (`:20-28`): `indice-huella` guarda `etiqueta tamaño` por libro, una línea
   cada uno; si coincide, termina.
2. **La mitad** (`:29-30`): las piezas de `mitad`.
3. **Pares de terminaciones** (`:31-40`): del archivo `piezas` de la casa (escrito por `hilos` con `partes`), las
   líneas con al menos 5 campos separados por tabulador, el quinto `fin`, el primero un número ≥ 2 (vale para dos raíces
   o más): un par `x ↔ y` de terminaciones (`_` = vacía).
4. **Familias** (`:41-64`): para cada palabra de sus libros y cada corte que deja una raíz de al menos 4 letras (hasta
   8 letras de terminación), dos palabras de la misma raíz se unen si sus terminaciones forman un par. Unión por
   conjuntos disjuntos; el jefe es la más dicha.
5. **Oraciones** (`:69-80`): rachas de 20 a 600 bytes sin `\n`, `.`, `!`, `?`, con su signo final si lo hay; la misma
   oración en dos libros cuenta una vez. Sus palabras de más de 2 letras que no son de la mitad dan su conjunto de
   familias; sin familias, se descarta.
6. **Archivos** (`:85-91`):

| Archivo | Formato |
|---|---|
| `indice-palabras` | `{FNV-1a de 32 bits de la palabra (antes de plegar), su familia}`, 2 qwords, ordenado por huella. |
| `indice-raices` | Por familia: `{dónde empiezan sus oraciones en indice-frases, cuántas}`, 2 qwords. |
| `indice-frases` | Las oraciones de cada familia, un qword cada una. |
| `indice-oraciones` | Por oración: `{número de libro, inicio, bytes, dónde empiezan sus familias, cuántas}`, 5 qwords. |
| `indice-familias` | Las familias de cada oración, ordenadas, un qword cada una. |
| `indice-libros` | Las etiquetas de los libros, una por línea, en el orden de su número. |

Medido (nota de la versión 8.63, 2026-12-12): se arma en menos de dos minutos.

---

## 13. El vigía "Cómo aprende"

`razar/vigia/vigia_teje.py` agrega la pestaña "Cómo aprende" (`vigia_teje.py:131`), escrita en `aprende.html` con
su historia en `aprende.json` (`:456-461`). Cuando cambia la fecha de `respuesta` en la casa (`:596-600`),
`anota_respuesta` (`:467-485`) agrega una entrada sólo si en `dialogo` hay una línea `vos:` más que la vez anterior
(la primera respuesta después de cada frase de él; la primera vez sólo toma la cuenta): hora, su última línea `vos:`,
el texto de `respuesta` y, de `escuela`, sus palabras 0 (lado abierto), 4 (juzgadas) y 3 (pagadas). La página (`pagina_aprende`, `:494-515`) muestra: fichas con las respuestas vistas, el lado
abierto de su cubo (de 100), las respuestas juzgadas, las pagadas y el porcentaje que le pagan; un gráfico (verde: la
parte de sus respuestas que le pagan; dorado: el lado abierto del cubo); y una tabla con las últimas 40 (hora, vos,
Luma, lado, le pagan). Se escribe al arrancar el vigía con la historia guardada (`:561-564`). Que el vigía se reinicie
solo cuando cambia su archivo es del commit d2cb5c8 y del mapa; no se verificó en este capítulo.

En modo 5, la pestaña "El juego" se reemplaza entera por `pagina_preguntas` (`vigia_teje.py:452`, `:518-547`): el
estudio lote por lote (rondas de estudio, aciertos estudiando y el control de las nunca vistas de cada vez) y el estado
("terminó: lista para charlar", "estudiando lo nuevo" o "naciendo: haciendo su control"). La cuenta de "Charlas tuyas
contestadas por su cubo" que arma `vigia_teje.py:397-402` queda en la lista `g5`, que se agrega a la página general
(`:448`) pero esa página se descarta en modo 5 (`:452`): no se muestra.

La línea en dorado (240, 196, 96) con la pregunta arriba de la respuesta es de la pantalla de Luma, no del vigía
([§10.6](#106-pantalla-y-canto)).

---

## 14. Constantes y límites

| Valor | Qué es | Origen | Fuente |
|---|---|---|---|
| 3 palabras por frase, 16 bits cada una | La huella de frase. | Criterio (diseño de la prueba 5). | `dialogos_juego.py:29-35`, `gen_leer.py:10320-10332` |
| ≥ 2 partes compartidas | Una línea es de la clase de la conjetura; un encadenamiento vale. | Criterio: la regla de los lugares (dos lugares, una clase). | `gen_leer.py:10414`, `:10698` |
| ≥ 4 letras (bytes en `g7_share`) | Palabra que cuenta para la brújula y el juez. | Criterio heredado ([capítulo 09, §1.3](09-luma-conversacion-y-respuesta.md#13-letras-palabras-y-huellas)). | `gen_leer.py:10460`, `:10501` |
| `BKK ≥ 2` | Oraciones mínimas para que un libro sea del tema. | Criterio: la regla del hueco. | `gen_leer.py:5196` |
| `k·BKBL > BKBK·L` | Libro del tema: mayor proporción de oraciones sobre la palabra. | Regla relativa al tamaño del libro; sin umbral. | `gen_leer.py:5197` |
| 6 oraciones | Ejemplos de libros que se guardan. | Heredado del capítulo 09 ([§12.3](09-luma-conversacion-y-respuesta.md#123-oración-sobre-la-palabra)). | `gen_leer.py:5023` |
| < 480 bytes | Largo máximo de una oración sobre la palabra. | Heredado. | `gen_leer.py:5057` |
| 1.000 bytes | Línea de él copiada a `G7_BUF`; lo leído de `respuesta`. | Tope de `D_IN` y `D_C`. | `gen_leer.py:6161`, `:6235` |
| 2.000 bytes | Lo que se le da a la voz (`G7_CB`, sala de 2.048). | Criterio. | `gen_leer.py:6183` |
| 16 entradas iniciales | `G9_MEM`; se duplica. | Crece con el uso. | `gen_leer.py:10514` |
| `K < 256` | El juego se activa al nacer. | Formato: la ronda guarda la cosa en 8 bits. | `gen_leer.py:9932`, `:1289-1292` |
| `K` vueltas (modo 5) contra `4·K` | Racha de llegada. | `4·K` es el criterio del banco (Razar contra EGG, el examen de Yui); `K` es "una vuelta perfecta". | `gen_leer.py:10889-10891`, `:1211-1216` |
| Tope de largo de las respuestas de la voz | Fijo desde la versión 5.93. | Declarado en las notas 8.63 y 8.77 como pendiente. | — |

---

## 15. Observaciones de verificación

Hechas leyendo el código el 2026-12-13; ninguna se comprobó en ejecución.

1. **`G10_WB` después de `g11_two`.** `g7_print` pide una sala nueva para `G10_WB` en cada llamada
   (`gen_leer.py:10297`), y `g11_two` llama a `g7_print` sobre mitades de la línea sin restituir `G10_WB`
   (`gen_leer.py:10718-10734`, sólo restituye `G7_BUF`, `G7_LEN`, `G7_PR`). `g7_done` llama a `g11_two` antes de
   `g10_chain` (`gen_leer.py:10407`, `:10419`, `:10422`), y `g10_chain` busca la palabra y la entidad del paso en
   `G10_WB` (`g10_has`). Si la línea tiene espacios, `G10_WB` queda con las palabras de la última mitad impresa: en
   general la línea sin su última palabra. Una entidad que sea la última palabra (por ejemplo *papá* en "¿de dónde es tu
   papá?") no se encontraría. El encadenamiento fue medido el 2026-12-12 con `g11_two` ya en el código (commit 1202e99
   anterior a 78a9074); no se verificó por qué camino contestó esa vez.
2. **`g9_judge` mira sólo hasta el primer salto de línea.** `bw_word` devuelve 0 al llegar a un byte 10
   ([capítulo 09, §1.3](09-luma-conversacion-y-respuesta.md#13-letras-palabras-y-huellas)); `g9_judge` termina en ese
   caso (`gen_leer.py:10501`). Lo que la voz trae después de su primera línea no se juzga.
3. **Dos mitades distintas.** `parts_shared` y `g7_share` usan el archivo `mitad` (palabras más dichas por
   ocurrencias, en los archivos `elibro-*`, `charla-libros` y `dialogo`); `g9_judge` usa `HF_T` de `dh_half` (palabras
   con más líneas, sobre la tabla `WFT` del cuerpo). La nota 8.77 las llama a las dos "la mitad de sus libros".
4. **`g7_share` no pliega tildes.** Mide el largo en bytes (`más` cuenta 4) y calcula la pieza para `mitad` sobre los
   bytes UTF-8 crudos, mientras `mitad` se escribió sin tildes: una palabra de la mitad con tilde o `ñ` no se reconoce
   como tal en la brújula.
5. **`g7_print` y `dialogos_juego.huella` difieren fuera de la tabla de §7.2.** Python quita toda marca combinante
   (por ejemplo `ç` → `c`, `â` → `a`); Janax trata como separador todo carácter no ASCII que no esté en la tabla. Una
   pregunta con esas letras tiene huellas distintas en el repertorio y en la charla.
6. **Respuestas con salto de línea en `dialogos-vivos`.** `g9_live` escribe la respuesta tal cual; lo que trae la voz
   puede contener bytes 10. `estudio_dialogos.py` lee por líneas: el resto de una respuesta así quedaría como líneas
   sin `|` y se descartaría.
7. **`G7_QN` cuenta al llegar, no al pasar a la escuela.** Una línea que pasa de `G7_PBUF` a `g7_ask`
   (`gen_leer.py:10442`, `:10925`) no incrementa `G7_QN` en ese momento: si llegó con `G7_RDY = 1` ya se contó en
   `pna_cs`; si llegó con `G7_RDY = 0` (`gen_leer.py:6151-6153`) no se cuenta nunca. Si la voz recibe la línea A
   después de que la línea B (que espera en `G7_PBUF`) fue contada, `G7_QS` toma la cuenta de B y la respuesta a A no
   se considera tardía aunque B ya la haya reemplazado.
8. **Salas que no se devuelven** ([§4.3](#43-salas-pedidas)): por cada línea, al menos `G10_WB` (dos veces si hay
   contexto, y otra por cada corte de `g11_two`); por cada pregunta, `G9_QBUF`; por cada aprendizaje, `G9_XC`; por
   cada cosa nueva, las siete filas que crecen en `g9_grow`. Crecen con la charla durante toda la vida.
9. **Comentarios que quedaron atrás del código.** `gen_leer.py:1190` y `:9980` dicen 256 bytes por respuesta; el
   código usa `{inicio, bytes}` y largo libre. `gen_leer.py:10538` dice que la respuesta está en `G9_TEACH + 200`; está
   en `G9_XA`, `G9_XL`. `gen_leer.py:5009` dice "hasta 7" oraciones; el código guarda hasta 6. `gen_leer.py:1265-1266`
   dice que en `dialogos-vivos` gana la respuesta más nueva; `estudio_dialogos.py` sólo deja reemplazar a una línea
   marcada `=`.
10. **Nota de la versión 8.63 contra el código.** La nota dice que su versión tejida por el canto aparece "cuando ya
    dijo todas las que encontró" (igual el comentario de `gen_leer.py:6917`, `:6992`). Con `CNB = 5`, `r_canto` pone
    `CNB = 1` antes de `rc_no`, y con todas dichas elige al azar entre ellas (`rc_lk`), sin canto.
11. **El capítulo 09 describe el estado anterior** en su §12.1 (el Libro contesta primero) y §12.6 (`CNB = 3`): hoy
    `wysg_pa` salta a `wysg_ph0` y `wysg_pd` usa `CNB = 5` ([§11](#11-el-libro-del-tema-en-la-voz)).
12. **Contexto de la línea.** Es la huella de lo último que mostró la escuela (`G7_AP`), que puede ser `no se`,
    `¿me enseñás a contestar a eso?` o la línea misma de él cuando se le enseñó; lo que dijo la voz no cuenta como
    contexto (no cambia `G7_AP`).
13. **Dos medidas del contexto.** El mapa (§3) dice que oír la pregunta con su contexto llevó de 32 % a 86 %; el
    comentario de `gen_leer.py:1225-1226`, que las cortas pasaron de 37 % a 91 %. No se resolvió si miden lo mismo.
14. **La sala del juez en el camino del libro del tema.** `jl`/`js` leen y escriben en `[JZP] + OFF`
    (`gen_leer.py:1371-1372`); la sala la crea `jz_room` la primera vez que alguien la llama. `wysg_pzd`, `dan_he`,
    `dan_free` y `dan_ohx` usan `BKC` a `BKO` sin llamar antes a `jz_room`. No se verificó que, en el proceso que corre
    ese paso (el pensador), `JZP` ya esté creada por otro camino cuando se llega ahí.
15. **`G9_REPL` puede quedar en 1.** Sólo lo vuelve a 0 el paso 1 de `g7_ask` después de aprender
    (`gen_leer.py:10356`); lo ponen a 1 `g9_ch0` (`:10427`) y `pnd_hj` (`:6272`). Si después de
    `¿qué tendría que contestar a «...»?` (o de una respuesta aprendida de la voz) él escribe una pregunta (termina en
    `?`), `G9_TEACH` vuelve a 0 pero `G9_REPL` sigue en 1. Mientras siga así: el próximo `g9_live`, por cualquier
    camino (clase, encadenar, pregunta doble, la voz), escribe la marca `=` en `dialogos-vivos` (`:10530`) y, si la
    huella ya era una cosa, reemplaza su respuesta (`g9g_ex`, `:10543`); y si llega a un paso 1 de `g7_ask` por
    `g9_ask0`, la respuesta se aprende con la huella de su última pregunta (`G7_PR ← G9_QPR`, `:10354`) y no con la de
    la línea que no supo.
16. **Lo de `pnd_hj` se aprende con la huella vigente.** `g9_live` usa `G7_PR` (§9.3); en `pnd_hj` es la huella de la
    última línea que pasó por `g7_print` en `g7_ask`, que es la línea dada a la voz si no llegó otra después (la
    comprobación de respuesta tardía lo asegura sólo con las salvedades de la observación 7).

---

## 16. Lo medido

En su charla, con su casa real; pocas preguntas en una noche, no un banco.

**2026-12-12** (nota de la versión 8.63):

| Le preguntó | Quién contestó | Respuesta |
|---|---|---|
| ¿Qué son los mamíferos? | su cubo, 1 ms | «Los mamíferos son animales vertebrados de sangre caliente que alimentan a sus crías con leche.» |
| ¿Qué es la fotosíntesis? (no la sabía) | su libro del tema, unos segundos | «La fotosíntesis oxigénica evolucionó hace 2700 millones de años, formando principalmente la atmósfera actual de nitrógeno-oxígeno.» |
| ¿De dónde es tu papá? | su cubo, encadenando | «Nico es de Junín, Mendoza, Argentina.» |

Antes del libro del tema, a "¿qué son los peces?" contestó con el Nilo del Éxodo: los siete ejemplos (seis en el
código actual, [§15](#15-observaciones-de-verificación)) se guardaban en el orden de lectura y ganaban siempre los
libros leídos primero.

**2026-12-13** (nota de la versión 8.77, después de renacer):

| Le preguntó | Respuesta |
|---|---|
| como estas? | «Estoy bien, gracias. ¿Y vos?» (de sus diálogos) |
| que son los peces? | «Los peces son animales vertebrados que viven en el agua y respiran por branquias.» |

`dialogos-vivos` no aprendió nada en esas dos: siguió en 47 líneas.

**2026-12-12** (del [mapa](../razar/mapa-charla-por-el-cubo.md), §4, para no repetirlo):

- La regla del hueco aplicada a toda la charla de una vez **encadena**: 316 palabras en una clase; 0 de 16. Se usa en
  chico, sobre los ejemplos que vienen al caso, o con elección mutua.
- Un diccionario de raíces armado a mano corta de más (*est* de *estás* y de *estrellas*): era una regla puesta, no un
  mecanismo.
- `hilos` sobre sus libros (56 MB, unos 46 minutos): 4.295 uniones; une por papel, así que junta sinónimos
  (*denominado ~ llamado*) y también hermanos y opuestos (*dos ~ tres*, *exists ~ forall*). Salida en
  `E:\tmp\hilos-luma`.
- Las piezas de sus palabras: `E:\tmp\hilos-partes\casa` (389.735 cambios, sobre su charla, su diálogo y el Quijote).

**En comentarios del código** (fecha en el comentario; condiciones no documentadas fuera de él):

- 2026-12-12, lote 2: lo que ya sabía, 261 rondas sin un error; lo nuevo, los 20 errores, y 16 de 34 acertadas a la
  primera vista (`gen_leer.py:1218-1220`).
- 2026-12-12: en una escuela nueva, con su memoria, su racha de 120 tardó 123 rondas (`luma.sh:49-50`).
- El índice se arma en menos de dos minutos (nota 8.63).

---

## 17. Lo que no está probado

De las notas de las versiones 8.63 y 8.77 y del mapa:

- Son pocas preguntas, no un banco. No se corrió la batería del proyecto en ninguna de las dos versiones. No se compiló
  instalador.
- La regla del juez (`g9_judge`) no se vio en vivo con una pregunta que su cubo no sepa.
- El juez separa lo que habla del tema de lo que no, pero no sabe si lo que dice es verdad: el Nilo para "¿qué son los
  peces?" comparte *peces* y pasaría.
- Un saludo que la voz conteste bien con otras palabras (*estoy* por *estás*) termina en `¿me enseñás?`: se le enseña
  una vez.
- Lo que no sabe lo lee dos veces de punta a punta (contar y leer el libro del tema): tarda unos segundos. El índice lo
  haría inmediato, pero no está conectado.
- Con una sola palabra fuerte, el libro del tema a veces es uno cercano y no el obvio: para los peces, su libro de la
  piel, que habla de las escamas de los peces.
- La ayuda mutua de la versión 8.63 aprendió todo lo que trajo la voz, también lo malo (así aprendió el Nilo para los
  peces y el párrafo del diario para el saludo); se corrigió a mano con líneas `=`. Desde la 8.77 pasa por el juez.
- Las respuestas de la voz tienen un tope fijo de largo desde la versión 5.93; pendiente que se ajuste solo.
- Sus cambios a su propio código siguen en pausa desde el 2026-12-12 a las 15:17; ninguno se borró. Pendiente
  devolverlos de a uno para encontrar el que la enfermaba (sospechosos: `r_ident_line`, `r_dlg_cite`, `r_mus_sing`;
  `50502` ya está en `codigo-no`).
- Pendiente (mapa, §5): la oración como átomo en la charla por el cubo de punta a punta: lo desconocido asociado a la
  pregunta conocida más próxima por Venn y contestado desde ahí; si no es clara, preguntar; las preguntas que comparten
  respuesta, de una clase. Hoy está hecha la parte de la clase por respuesta igual y por dos partes compartidas
  ([§8.2](#82-la-clase-de-lo-más-próximo), [§9.4](#94-estudiar-en-el-instante-g9_grow)).
- Pendiente (mapa, §5): bajar la regla de los lugares a los pisos de abajo con el átomo como parámetro; estudiar la
  naturaleza de la pensadora antes de reducirla más ("no es lenta: los daños en memoria la vuelven lenta").
- Las observaciones de [§15](#15-observaciones-de-verificación) salen de leer el código y no se comprobaron en
  ejecución.
