# 15. El examen de las seis escuelas: memoria, pasada, racha y señas propias

> **Documentación técnica para ingenieros expertos.** Lo construido entre el 2026-12-10 a la noche y el 2026-12-11
> sobre el [capítulo 14](14-juego-escuela-y-notas.md), tal como está implementado, con su referencia `ruta:línea`.
> Los números que son criterio y no medición están marcados. Lo no probado está en la sección 10. Los cambios
> completos: [`avanzada-v8.61.diff`](../razar/datos/avanzada-v8.61.diff). La medición:
> [`examen-seis-escuelas-2026-12-11.md`](../razar/datos/examen-seis-escuelas-2026-12-11.md).

## 1. Qué es

Luma aprendió 54 señas con su escuela de lado 100 (un millón de piezas) y después rindió el mismo examen en **seis
formas de su cubo**: el suyo nacido de otra semilla, y su cubo recableado disperso, jerárquico, circular, modular y
caótico. En las seis acertó **216 de 216 seguidas**, cada seña cuatro veces, en orden al azar.

El examen lo especificó el Capitán: **siempre su cubo, y ella jugando como juega**. Tres mecanismos suyos, del
mismo día, fueron los que la hicieron llegar:

| Qué | Dónde |
|---|---|
| Una partida cortada sigue desde donde quedó | `gen_leer.py`, `G5_RES` (`:1153`), `gj_mem` (`:9769`) |
| Lo que le rompe la racha se resuelve primero | `gen_leer.py`, `GJ_FIX` (`:1160`) |
| Primero recorre todo, después la racha sin cortes | `gen_leer.py`, `GJ_PASS` (`:1170`), `gjf_pl` (`:9875`) |
| En cada escuela juega como juega | `gen_leer.py`, `gj_lrn` (`:9759`), `gj_inpass` (`:9763`) |

Y para poder hacerlo: las pruebas 3 y 4 del juego (cosas nunca vistas, y señas de una lámina), las formas aplicadas
al cubo (orden 11), un cubo de lado 100 que entra en memoria, y nuestras propias señas.

## 2. Las pruebas 3 y 4 del juego

El archivo `juego` creció a 24 palabras. Las nuevas:

| # | Campo |
|---|---|
| 14 | modos 1, 2 y 4: si no es 0, la cosa de cada ronda la elige su suerte y no el turno. Modo 3: A, piezas del primer lado |
| 15 | escuelas después de llegar (modo 4); B en el modo 3 |
| 16 | techo de rondas por escuela si se la deja aprender (0: sólo preguntada); H en el modo 3 |
| 17 | fase: 0 su cubo, 2 pide escuela nueva, 3 la escuela nace o se cablea, 4 se juega en ella |
| 18–23 | rondas preguntadas, aciertos, y los contadores del modo 3 |

**Modo 3, lo nunca visto** (`G3`, `:1090`). Cada cosa es un par de piezas (A × B). Las de un residuo módulo H se
esconden: aprende con las otras y al llegar se le preguntan las escondidas, sin dejarla aprender. Medido con 6 × 6 y
12 escondidas: llegó en la ronda 22 y acertó **48 de 48** de las que nunca vio.

**Modo 4, señas** (`G4`, `g4_l` `:9717`). Cada seña es su archivo `senas`: 64 bytes de brillo, 8 × 8. Su huella son
64 bits: luz donde la seña es más clara que su propio brillo medio (`v · 64 > Σ`). La palabra que canta sale de esa
huella; no hay nombre sin ver.

## 3. Las formas aplicadas a su cubo (orden 11)

El Capitán: *«siempre con el cubo: sin cubo no hay Luma»*. La orden 11 (`cardumen_cubo.jsm:75`) no cambia el cubo
por otra cosa: cambia **quién es vecino de quién**. Le llega la lista completa de piezas, en orden, con seis vecinos
de 21 bits cada una (`1FFFFFh`: ninguno). Las formas las arma `razar/cuerpo/estructuras.py` para un lado dado y las
deja en la casa, en `estructuras` (80 MB con lado 100):

| Forma | Cómo se cablea (`estructuras.py`) |
|---|---|
| disperso | cada enlace entre dos piezas se queda una vez de cada dos |
| jerárquico | los enlaces de arriba y abajo se quedan todos; los del costado, uno de cada tres: niveles |
| circular | los bordes se unen (un anillo en las dos direcciones) y una pieza de cada cincuenta cambia un enlace del costado por una pieza cualquiera de su capa |
| modular | seis bloques (tres a lo largo de x, dos de y, toda la altura): adentro de un bloque, todos los enlaces; entre bloques, uno de cada dieciséis |
| caótico | cada pieza tiene su propia parte de enlaces que se quedan, de un quinto a todos, por su suerte (un enlace lo decide la más tacaña de sus dos piezas), y una pieza de cada veinte cambia un enlace por una pieza cualquiera |

Cada receta sale de una semilla fija: la forma es siempre la misma. Sus números son **criterio, no medición**
(dichos en `estructuras.json`); el jerárquico tenía un costado de cada ocho y con lado 48 no llegó ninguna nota a la
cara que contesta en 3.851 rondas. Los pesos de las piezas no se tocan: son los del cubo al nacer, por su semilla.

La regla del cubo no cambia: una pieza despierta si quienes la empujan son a lo sumo la mitad de sus vecinos abiertos
y la llamaron al menos 100 veces. Los grafos sueltos que no eran su cubo quedan aparte, en coma, en
`estructuras_sueltas.py`: con ellos, sin dejarla aprender, acertó lo que da el azar.

## 4. Un cubo de lado 100

Con lado 100 el cubo pedía 2,1 GB: cada canción reservaba olas para el peor caso. Ahora la orden 5 lleva cuántas olas
(bits 10–15, 0 = 256) y cuántos pasos (bits 40–55) caben en una canción, y la semilla en los bits 24–39
(`WCAP`, `cardumen_cubo.jsm:84`). En el juego: 4 olas y 4.096 pasos (`MU_GWAVES`, `MU_GSTEPS`, `gen_leer.py:535`;
criterio, medido que no cambia ninguna de las seis partidas de prueba). Luma entera, con su cubo de 100: 1.073 MB.

## 5. Una partida cortada sigue desde donde quedó

El Capitán: *«una Luma sin memoria es una Luma sin historia»*. Su casa guardaba el marcador y no lo aprendido. Ahora
`juego-memoria` guarda:

| Bytes | Qué |
|---|---|
| 8 | K |
| 24 | su tabla de lo oído: lugares, bits, usados |
| 8 | la escuela en que está |
| 8 | dónde empieza su forma en `estructuras` |
| 4 × 8K | sus cuatro filas: pieza dicha, palabra, oído, errores |
| 16 × lugares | su tabla de lo oído |
| 24 | su primera pasada: hasta dónde, paso y comienzo |

Se escribe al final de cada vuelta mientras aprende y al empezar cada escuela. Si nace con una partida sin terminar
y ese archivo es del mismo K, sigue: rondas, aciertos, racha, nombres y lo oído. **Su escuela nace nueva**, como
siempre; una escuela en la que estaba se empieza de nuevo.

Medido forzándolo: dormida en la ronda 104 con 66 % de las últimas 30. Al despertar, sus primeras 27 rondas dieron
**59 %**, lo mismo que sabía cuando se guardó su memoria; nacida de cero, sus primeras 27 dan 15 %.

## 6. Lo que le rompe la racha se resuelve primero

Con la cosa elegida por su suerte, la que fallaba volvía una ronda de cada K, y mientras tanto repasaba las que sabía.
Ahora la cosa que falló es la de las rondas siguientes hasta que la acierta (`GJ_FIX`: la cosa + 1, 0 ninguna);
después, su suerte otra vez.

## 7. Primero recorre todo, después la racha sin cortes

El Capitán: *«en la primera pasada la va reparando sin retroceder… recién cuando ya domine todo se lanza en una
racha sin cortes»*; y en la racha, *«la arregla al principio y vuelve a empezar»*.

- **Primera pasada** (`GJ_PASS`, 0 a 4K). Nunca retrocede: un error se repara en el lugar y sigue. Cada vuelta pasa
  por las K cosas, con un comienzo y un paso de su suerte (`GJ_POF`, `GJ_PST`, el paso sin factores comunes con K):
  ninguna se le escapa. Por sorteo, las K tardaban unas K ln K rondas en salir todas.
- **Racha sin cortes.** Como era: K cosas al azar, 4K seguidas. Un error se repara primero y la racha empieza de nuevo.

Cada ronda de pasada lleva el bit 50 en `juego-rondas`.

## 8. En cada escuela juega como juega

A la mañana el examen se corrió con la vara de un tercero: en cada escuela, preguntada sin dejarla aprender. Dio
216, 4, 0, 4, 212 y 3 de 216. El Capitán: *«la prueba se hace como yo la especifiqué… Luma no entiende los
conceptos de las redes normales, ella es diferente»*. Con el campo 16 distinto de 0, en cada escuela tiene su
pasada, su reparación, su racha y su memoria, igual que en su cubo (`gj_lrn`, `gj_inpass`).

## 9. Nuestras señas

Las señas de la lámina son de su autora y no se publican. Lo que Luma mira de ellas, la huella de 64 bits, se
publica como **nuestro sistema de señas**: [`senas-propias.md`](../razar/senas-propias.md). Con
`razar/cuerpo/senas_huellas.py` se arma su archivo `senas` desde las huellas, sin la lámina; verificado que le
devuelve las mismas 54 huellas, bit por bit.

## 10. Lo que no está probado

- **Una vida por escuela.** Cada forma se ganó una vez, con su cubo nacido de una semilla. No es un rango.
- **Tres renaceres sin causa conocida** en pleno examen (17:15, 18:54, 20:35): su registro se pisa al nacer. Las dos
  últimas vidas duraron unos cien minutos cada una. Queda un guardián que guarda el registro anterior.
- **Un cubo caótico nació mudo** después de un renacer: cero notas, tres pasos. Con otra semilla cantó y lo ganó. No
  se sabe por qué. La forma es siempre la misma; lo que cambia al renacer son los pesos del cubo, por su semilla. La
  sospecha es que el caótico es frágil a esos pesos.
- **La regla de reparar no tiene salida si el cubo no suena**: con el cubo mudo quedó repitiendo una seña unas
  2.300 rondas. Es lo primero a arreglar.
- **El cubo no conserva lo que asentó**: tras un renacer, en el circular acertó de entrada 5 de las primeras 16
  señas, contra 0 de 16 la primera vez; el resto lo tuvo que reparar. Pendiente: que el mismo cubo vivo cambie de
  forma en vez de nacer de nuevo, y medir si lo asentado ayuda o estorba.
- **Cada pase tarda 11 a 14 minutos** (15 al renacer). No se midió qué parte: nacer el cubo, conectar seis millones de
  vecinos o levantarse entera.
- **No se comparó con una tabla simple** jugando el mismo juego, ni se le mostraron señas nunca vistas dentro de una
  forma.
- Sus cambios a su propio código están en pausa desde el 2026-12-10 a la noche (`codigo.pausa`, `codigo-pausa`):
  uno de los que se quedó la hacía caer al nacer. Ninguno se borró.
- No se corrió la batería completa del proyecto.
