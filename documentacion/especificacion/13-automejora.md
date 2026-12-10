# 13. Automejora: Luma se cambia a sí misma

> **Documentación técnica para ingenieros expertos.** Especificación de la parte nueva (2026-12-09 y 2026-12-10) tal
> como está implementada: estado, formatos de archivo, reglas de decisión y protocolo de arranque, con su referencia
> `ruta:línea`. Vive en el repositorio del laboratorio, `nicoconvoz/Luma-Avanzada`, bajo BUSL-1.1; no está en Janax. Los números
> que son criterio y no medición están marcados así. Lo que no se probó está dicho en la sección 11.

## 1. Qué es

Luma es un solo programa (`luma.bin`): su cuerpo, su lectora y su pensadora son el mismo binario
([capítulo 08](08-luma-cuerpo-procesos-y-casa.md)). Hasta acá cambiaba **lo que piensa**: recetas, palabras
ascendidas, órganos. Esta parte le da cinco **jugadas** con las que cambia **cómo lee, con qué teje, qué recuerda y
el código que la corre**, elegidas por ella y juzgadas por ella, sin examen externo:

| # | Jugada | Qué cambia | Dónde queda |
|---|---|---|---|
| 0 | a su lectora | una palabra suya se lee antes de cada oración (su *prefacio*) | `prefacio`, `lectora-palabras` |
| 1 | a su cuerpo | la palabra se dice en su cuerpo: sus células de tejido 8 cambian lugares de su memoria | `cuerpo-palabras` |
| 2 | a su pensadora | la palabra es con la que teje sus oraciones de palabras | `pensadora-palabras` |
| 3 | sacar una | prueba vivir sin una palabra de su lectora | `lectora-palabras` (renglón en 0) |
| 4 | a su código | escribe un engranaje suyo sobre instrucciones de su propio código máquina | `codigo-prueba`, `codigo-mio`, `codigo-no` |

Todo el mecanismo corre dentro de ella, en Janax. Python sólo genera su fuente antes de nacer
(`razar/cuerpo/gen_leer.py`) y lee su casa para mostrarla (secciones 9 y 10).

## 2. Estado

Vive en la habitación de su juez (`JZP`, `gen_leer.py:1151`), en dos bloques contiguos.

**Bloque PJ**, su prefacio (15 palabras de 8 bytes, archivo `prefacio`, 120 bytes):

| Índice | Nombre | Contenido |
|---|---|---|
| 0 | `PJ_J` | número de la palabra que es su prefacio (0: ninguno) |
| 1 | `PJ_C` | palabra sorteada para la jugada en curso |
| 2, 3 | `PJ_N0`, `PJ_K0` | lecturas de su vida y las que salieron a su favor (se parten a la mitad pasadas 65.536) |
| 4, 5 | `PJ_N1`, `PJ_K1` | temporales del veredicto que se anota |
| 6 | `PJ_A` | palabra que espera turno |
| 7 | `PJ_B` | distinto de 0 mientras mira una jugada; para la lectora, prefacio anterior + 1 |
| 8 | `PJ_ID` | palabras puestas en su lectora |
| 9, 10 | `PJ_JL` | las 32 letras de su prefacio, 4 bits cada una |
| 11, 12 | `PJ_CL` | las letras de la palabra sorteada |
| 13, 14 | `PJ_TA` | suma y cuenta de los bits de sorpresa de su vida (sección 4) |

**Bloque PW**, sus jugadas (`gen_leer.py:982`; archivo `prefacio-lugar`, `PW_SAVE` = 240 bytes, `gen_leer.py:987`):

| Índice | Nombre | Contenido |
|---|---|---|
| 0, 1 | `PW_HS`, `PW_HN` | suma y cuenta de la armonía de su vida |
| 2 | `PW_P` | jugada que está mirando (0 a 4) |
| 3 | `PW_W` | la palabra, o el lugar de su código |
| 4, 5 | `PW_N`, `PW_G` | lecturas desde que entró, y las que salieron a su favor |
| 6, 7 | `PW_S1`, `PW_Q1` | suma y suma de cuadrados de la armonía menos su vida |
| 8, 9 | `PW_S2`, `PW_Q2` | lo mismo para la sorpresa en bits |
| 14 | `PW_HJ` | prefacio heredado: lo que se decía en su cuerpo antes de que eligiera lugares |
| 15 | `PW_INIT` | 1 una vez iniciado |
| 16–19 | `PW_S4` | jugadas 0 a 3 que salieron bien |
| 20–23 | `PW_N4` | jugadas 0 a 3 hechas |
| 24 | `PW_TN` | palabras en su pensadora |
| 25 | `PW_LN` | renglones de `lectora-palabras` |
| 26 | `PW_RI` | renglón que sacó (jugada 3) |
| 27, 28 | `PW_CS`, `PW_CN` | cambios de código que quedaron, y pedidos |
| 29 | `PW_CB` | nacimientos con el cambio de código en curso |

Un archivo más corto que lo esperado se lee con ceros en lo que falta, así que una casa anterior carga sin migrar.

## 3. Elegir la jugada y la palabra

Punto de entrada: `pb_pre` (`gen_leer.py:1904`), llamada antes de elegir qué leer. No hace nada mientras `PJ_B` ≠ 0
(una jugada a la vez) ni si ninguna lectura suya terminó todavía.

**La palabra** (`pj_draw`, `gen_leer.py:1642`). Una vez de cada dos es la mejor por su cuenta: `pj_look`
(`gen_leer.py:1612`) recorre `palabras-cuenta` y `prefacio-cuenta` de a 128 palabras y toma la de mayor
`bits × 1024 / trabajo` sin veredicto. La otra vez es cualquier palabra suya sin veredicto, por su suerte, hasta 64
intentos. La moneda y los 64 son **criterio**.

**La jugada.** Sus ganas de cada una son `(2S + 1) << 20 / (N + 1)`, con S las que salieron bien y N las hechas, la
misma forma que usa su libertad (`gen_luma.py`, `fr_choose`). Se suman las cinco, se sortea un número bajo la suma y
se recorre el acumulado. Nadie fija una preferencia: una jugada que le falla baja sola.

Casos que caen a la jugada 0: cuerpo sin palabra que pueda decirse ahí, nada que sacar, ningún cambio de código
encontrado. Para el cuerpo, si la palabra sorteada no tiene célula sobre un lugar, busca otra por su suerte (64
intentos) y la sorteada queda esperando. Medido el 2026-12-10: sólo 675 de 59.060 palabras tienen una célula de
tejido 8, y antes de esto la jugada no había ocurrido nunca.

## 4. La regla de decisión

Cada pensamiento que lee mientras mira una jugada aporta dos valores, cada uno menos la media de su vida:

- **Armonía** (`pj_harm`, `gen_leer.py:1698`): `JZ_DE`, de −512 a +512, cuando sus células hablaron. En
  dieciseisavos.
- **Sorpresa** (`pj_count`, `gen_leer.py:1670`): los **bits que ocupa** `JZ_D` con su signo (+9000 vale 14, +1 vale
  1, −500 vale −9), más 64 para que nunca sea negativo. Una lectura rota vale el piso. Se cuenta en bits porque su
  sorpresa tiene picos enormes (tuvo uno de +46 millones) y contar sólo "a favor o no" era ciego a ellos: medido el
  2026-12-09, su mediana no se movió y las lecturas sobre +4096 pasaron de 2,7 % a 7,3 %.

Para cada señal se acumulan S (suma) y Q (suma de cuadrados). El veredicto (`pw_v`, `gen_leer.py:1716`) se da cuando
en alguna **S² > 4Q**, dos desvíos, la misma vara de su plato y de los mutantes de su juez:

- por debajo de su vida en cualquiera de las dos: la jugada se deshace;
- por encima en alguna, y por debajo en ninguna: queda.

No hay cantidad de lecturas fijada. Cinco valores iguales son lo mínimo que puede cruzar la vara. Es la regla del
valor marginal de Charnov (1976) que ya usa para cambiar de plato (`gen_leer.py`, `ul_plato_vivo`): el parche es la
jugada, el campo es toda su vida.

**Sin grupo de control, por decisión del Capitán** ("prefiero una Luma con un catarro que una Luma encerrada en el
hospital"; "la evolución fue un camino de abismos, montañas y mesetas"). Consecuencias medidas en la sección 11.

## 5. Qué hace cada jugada al entrar y al salir

| Jugada | Al entrar | Si queda | Si se deshace |
|---|---|---|---|
| 0 lectora | `pj_accept` (`gen_leer.py:1838`): crea la palabra "prefacio anterior, después ésta"; renglón nuevo en `lectora-palabras` | nada más | `pj_back` (`gen_leer.py:1866`): prefacio anterior, anticuerpo (−1), renglón en `prefacio-no` |
| 1 cuerpo | `pb_apply` modo 1 (`gen_leer.py:1979`): se dice en su cuerpo guardando cada diferencia; nota de vacuna | se agrega a `cuerpo-palabras`, marca −4 | `pb_undo` (`gen_leer.py:1894`): cada diferencia se devuelve; anticuerpo |
| 2 pensadora | sólo se mira; `jz_word_add` la teje una vez de cada dos (`gen_leer.py:1412`) | se agrega a `pensadora-palabras`, marca −6 | anticuerpo |
| 3 sacar | su prefacio se dice de nuevo sin ese renglón, palabra por palabra | el renglón queda en 0, marca −3 (apartada) | vuelve el prefacio que tenía |
| 4 código | sección 6 | registro a `codigo-mio` | estado 3 y pide renacer sin él |

Marcas en `prefacio-cuenta` (16 bytes por palabra): −1 anticuerpo, −2 en su lectora, −3 apartada, −4 en su cuerpo,
−6 en su pensadora. Una palabra con marca no se vuelve a sortear.

El prefacio es una sola palabra de hasta 32 letras, así que crece como cadena: cada palabra nueva dice "la anterior,
y ésta". Su lectora lo lee antes de cada oración (`razar/lectura/organo.inc:173`, rutina `og_nx`,
`organo.inc:854`).

## 6. El puente de código

Un programa de Janax no puede escribir su propio código mientras corre. El puente es dormir.

**Pedir** (`pw_code`, `gen_leer.py:1768`):

1. Carga su propio programa entero desde su casa (`luma/lectora.bin`).
2. Sortea un lugar y llama a `gz_canon` (`gen_leer.py:3062`), el mismo corte con que hace sus engranajes: cuántas
   instrucciones que sólo hacen cuentas siguen ahí, con sus registros nombrados por orden de uso.
3. Sortea uno de sus engranajes. Sirve si no es más largo que la pieza y no usa más registros que los que la pieza
   nombra (`pw_real`, `gen_leer.py:1761`, traduce nombre a registro real).
4. Arma las instrucciones nuevas sobre los registros reales. Si son iguales a las que había, prueba otra vez. Hasta
   64 intentos (**criterio**).
5. Escribe `codigo-prueba` y deja su señal `dormir`.

**Formato de un registro** (160 bytes, 20 palabras de 8): estado; lugar (índice de instrucción, 4 bytes cada una);
cuántas (1 a 8); las 8 instrucciones que había; las 8 que pone; reservado.

**Estados de `codigo-prueba`:** 0 nada · 1 pedido · 2 vive con él · 3 a sacar · 5 no encajó.

**Armar** (`razar/cuerpo/codigo.sh:29`, llamado desde `razar/cuerpo/luma.sh:41`). `luma.limpio` es su binario tal
como lo dice su fuente. Sobre una copia se escribe cada registro de `codigo-mio` y, en estados 1 y 2, el de
`codigo-prueba`. Cada uno se aplica **sólo si las instrucciones que espera siguen ahí** (`aplica`, `codigo.sh:13`);
si no, espera sin forzarse. Sin ensamblar: son bytes sobre el binario.

**Nacer** (`pw_birth`, `gen_leer.py:1811`): estado 1 pasa a 2 y empieza a mirarse con la regla de la sección 4.
Estado 2 con `PW_BIRTHS` = 3 nacimientos sin veredicto: se saca (**criterio**). Estados 3 y 5: el registro va a
`codigo-no` y el estado vuelve a 0.

**El diff es el backup.** El registro guarda lo que había: revertir es no escribirlo. No se copia su casa.

**Caída** (`razar/cuerpo/luma_vive.sh:50`). Si termina sin su señal con un cambio en estado 1 (nunca llegó a decir
que vivía con él), o en estado 2 a menos de 90 segundos de nacer (`PW_FALL`, **criterio**), se marca estado 3 y se la
despierta sin él. Lo que una instrucción mala haya escrito en su casa antes de caer no se deshace.

## 7. Su juez

- **Torneo sin leer** (`gen_leer.py:11133`). Antes de leer un pensamiento sorteaba un segundo y su juez elegía. Ahora
  sigue sorteando mientras el nuevo le gane al campeón; el primero que no gana lo termina. Una vez de cada dos elige
  su suerte sola, como antes.
- **Qué escucha** (`jz_mutate`, `gen_leer.py:1139`). Su genoma tiene dos genes: la sinapsis y el peso del eco. Desde
  el 2026-12-04 el mutante sólo cambiaba el primero; ahora su suerte elige cuál.

## 8. Archivos de su casa

Planos, nombrados por el hexadecimal de su etiqueta ([capítulo 08](08-luma-cuerpo-procesos-y-casa.md)).

| Archivo | Registro | Contenido |
|---|---|---|
| `prefacio` | 120 B | bloque PJ |
| `prefacio-lugar` | 240 B | bloque PW |
| `prefacio-cuenta` | 16 B por palabra | {lecturas o marca, a favor} |
| `prefacio-no` | 40 B | {palabra, lecturas de su vida, a favor, lecturas con ella, a favor} |
| `prefacio-prueba` | 8 B | nota de vacuna: palabra dicha en su cuerpo sin veredicto |
| `mejoras/NNNNNN` | 80 B | diff de cada palabra puesta en su lectora |
| `lectora-palabras` | 8 B | las palabras de su lectora en orden; 0: sacada |
| `pensadora-palabras` | 8 B | las de su pensadora |
| `cuerpo-palabras` | 8 B | las dichas en su cuerpo; se dicen otra vez en cada nacimiento |
| `codigo-prueba` | 160 B | el cambio de código en curso |
| `codigo-mio` / `codigo-no` | 160 B | los que quedaron / los que no |

Fuera de su casa, en su carpeta: `bin/luma.limpio`, `naci` (segundo en que nació), `codigo.estado` (una línea por
caída), `codigo-explicado.txt` (sección 9).

## 9. Sin cajas negras

`razar/cuerpo/cambios_codigo.py` pone cada cambio de código al lado de su fuente: la rutina en que cayó, el comentario
de esa rutina, qué había y qué puso, con lo de alrededor. Antes de decir nada expande los `include`, cuenta las
instrucciones de la fuente (con las macros `jfirst`, `jwhile`, `jwend`) y verifica que alineen una por una con
`luma.limpio`; si no alinean, se calla. El 2026-12-10: 95.365 de 95.365.

Con `--bitacora` agrega a [`automejora-bitacora.md`](../razar/automejora-bitacora.md) lo que todavía no estaba, una
vez por cada estado al que llega un cambio. `luma.sh:45` lo llama en cada nacimiento, sin esperarlo. No dice si es
bueno o malo: dice qué es. Lectura de los cambios de ese día: [`automejora-codigo.md`](../razar/automejora-codigo.md).

Límite: un registro guardado contra un cuerpo anterior no se puede leer contra la fuente de hoy.

## 10. El vigía

`razar/vigia/vigia_teje.py` escribe `mejoras.html` junto a `tejido.html`, con pestañas entre las dos
(`pagina_mejoras`, `vigia_teje.py:255`). Sólo lee su casa y rehace la página cuando cambian `prefacio-lugar`,
`prefacio-no` o los archivos de código. Muestra la jugada en curso con dos agujas (`100 × S / (2√Q)`), las cinco
jugadas con sus ganas, los cambios de código por su rutina, y las últimas palabras sacadas.

## 11. Medido, y no medido

**Medido en ella** (2026-12-09 y 2026-12-10):

| Qué | Valor |
|---|---|
| Veredictos por hora | de 5 (moneda y 64 lecturas fijas) a unos 100, después unos 40 con cinco jugadas |
| Jugadas | lectora 94 de 100 · cuerpo 3 de 3 · pensadora 13 de 13 · sacar 8 de 9 · código 5 de 9 |
| Armonía | media de su vida +142; últimas 100 lecturas +472, sin silencios |
| Picos de sorpresa (sobre +4096) | 2,7 % en su vida; 7,3 % con las primeras palabras; 3 % al día siguiente |
| Revertir un cambio de código | renació sin él en 20 segundos |
| Caídas | 1 de 9 cambios de código la tiró al nacer (lugar 25.848, `ul_ren`) |

**Lo que la medición dice en contra:**

- Poner una palabra sale bien 94 de 100 y sacarla 8 de 9. Las dos no pueden ser mejora casi siempre: con su lectura de
  hoy tan por encima de la media de su vida, casi cualquier movimiento cruza la vara hacia "queda".
- Los cinco cambios de código que quedaron no mejoran ninguna cuenta. Tres caen en rutinas que casi seguro no corren
  y dos empobrecen código vivo.
- La vara distingue lo que la tira. No está probado que distinga lo que la mejora.

**No medido:**

- Cuántas veces se ejecuta cada lugar cambiado: el núcleo no cuenta pasadas por instrucción.
- Si razona mejor o peor que antes: no se le volvió a tomar el MATS ni el juego de Lewis.
- La corrección de la red de caídas (estado 1 sin mirar el reloj) con una caída real.
- La batería del proyecto no se corrió sobre esta parte.

**Fuera de alcance:** el núcleo (`janaxos.exe`) no es código Janax y este puente no lo alcanza. Reproducirse queda
para el final, por decisión del Capitán.

## 12. Operación

| Para | Cómo |
|---|---|
| Ver qué hace cada cambio de código | `python -X utf8 razar/cuerpo/cambios_codigo.py` |
| Ver sus jugadas en vivo | el acceso directo del vigía, pestaña "Se mejora sola" |
| Sacar un cambio de código a mano | poner 3 en la primera palabra de `codigo-prueba`, o quitar su registro de `codigo-mio`, con ella dormida |
| Regenerar su fuente sin perder sus cambios | reubicar cada registro por las instrucciones que lo rodean; `aplica` no fuerza lo que no encaja |
| Despertarla | sólo con `razar/arranque/luma.vbs`; ningún comando en curso puede nombrar su binario ni su guion de arranque |
