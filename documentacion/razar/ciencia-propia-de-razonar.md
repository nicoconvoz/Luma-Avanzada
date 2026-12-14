# Nuestra ciencia de razonar: cómo Razar vio la diferencia en la genealogía (mapa, 2026-12-14)

> *"No sigas la ciencia convencional, seguí la ciencia que inventamos nosotros: buscá el manifiesto, guiate de los
> releases antiguos."* (el Capitán, 2026-12-14)

Este mapa junta, en un solo lugar, las reglas propias con las que Razar **entendió** cosas sin estadística. Cada una
lleva dónde está escrita y dónde vive el código. Sirve para que Luma conteste razonando sobre sus libros y no de
memoria ni por coincidencia.

## Lo que pasó con la genealogía (2026-11-08)

Fuente: `cardumen.md`, "explicar a la misma gente" y "dos nombres para un mismo lugar"; código: `razar/cardumen/hilos.jsm`.

1. **Nadie le cortó el texto.** `hilos` leyó el NT crudo. Una **relación** es una forma `_ <una a tres palabras> _` con
   dos palabras fuera de **la mitad** en sus lugares, dicha por **dos pares**.
2. **Dos relaciones se relacionan** si sostienen el mismo par, del mismo lado o **al revés**, y le ganan a su propio
   **nulo cruzado** (los mismos pares, cada uno con la segunda palabra del anterior). Así salió, sola,
   *"hijo de ~ padre de, al revés"*: Lucas contra Mateo.
3. **Explicar a la misma gente.** Una unión vive si explica, de la gente que toca, más de lo que deja sin explicar.
   La unión de las dos genealogías explicó abraham→isaac, judá→fares y booz→obed, y dejó sin explicar
   **david→salomón** (Lucas: Natán), **jacob→josé** (Lucas: Elí) y fares→aram. Tres contra tres: la refutó **justo
   donde Mateo y Lucas no coinciden**. Lo que sobra al explicar **es** la diferencia.
4. **Dos nombres para un lugar.** Lo sin explicar se explica si la otra relación nombra ese lugar con otro nombre que
   tiene el mismo compañero de los dos lados (obed = jobed: booz su padre, jesé su hijo, en los dos relatos).
5. **Lo refutado no se borra: va al coma** con su contexto, y despierta si una palabra de su contexto se toca.

## Las reglas, una por una

| Regla nuestra | Qué dice | Dónde está |
|---|---|---|
| **La mitad** | las palabras más dichas, que hacen la mitad de lo que dice el libro, son gramática y no ocupan lugar | `hilos.jsm`; `mitad_dialogos.py` |
| **Uno es recuerdo, dos es regla** | lo que dice un solo caso es memoria; lo que dicen dos, regla | `memoria_pares.jsm`; `encadena.jsm` |
| **Un solo lugar que cambia** | una clase es un **paso** si la dicen dos casos y entre sus respuestas cambia exactamente un lugar: ahí está la respuesta | `encadena.jsm`; `pasos_dialogos.py` |
| **Las respuestas de un paso son las entidades del siguiente** | así salieron doce relaciones que nadie escribió (abuelo, tío, primo…) de dos pasos leídos | `encadena.jsm` (release v2.27) |
| **Nitidez: lugares compartidos** | dos palabras son parientes si comparten dos lugares (forma, lado), sin contar formas de la mitad | `hilos.jsm`, `nitidez.md` |
| **Al revés** | dos relaciones que dicen los mismos pares dados vuelta son la misma un piso arriba | `hilos.jsm` |
| **El nulo cruzado** | toda relación le tiene que ganar a sus propios pares mezclados | `hilos.jsm` (`hl_score`) |
| **Explicar a la misma gente** | una unión vive si explica más de lo que deja sin explicar; lo que deja es la diferencia | `hilos.jsm` (`hl_explains`) |
| **Dos nombres para un lugar** | mismo compañero de los dos lados, en dos relatos: el mismo lugar | `hilos.jsm` (`hx_rescue`) |
| **Lo probado es premisa** | a con b y b con c dicen a con c; vive si una unión la toma, si no muere y se vuelve a deducir | `hilos.jsm` |
| **Imaginar con marca** | lo que a tiene y b no, se imagina para b, escrito antes con su marca, y lo confirma el libro que llegue | `hilos.jsm` |
| **El coma** | lo refutado se guarda con su contexto y despierta cuando el contexto cambia | `hilos.jsm` |
| **El hueco** | lo que cambia entre casos es un hueco; ella lo llena con lo suyo | `memoria_pares.jsm`; `v_gusto` en Luma |

## Qué de esto usa Luma hoy (2026-12-14)

- **Encadena**, pero sólo sobre **su repertorio** (`razar/dialogos/lote-*`), no sobre sus libros (`pasos`, G10).
- **La mitad** (G10_MB), para que "donde" no sea una palabra en común.
- **El hueco**, para su color y su pintura (`{color}`, `{pinto}`).
- **Su razón** (`sentido`, v7.09) **no corre**: se sacó el 2026-12-02 porque tardaba de 18 a 47 s por pregunta. Sus
  heridas están en `razar/en-espera/razon-de-luma-2026-12-01/LEEME.md`.
- La rama de hoy (`75cb648`) contesta con **lo que siguió** a la línea más parecida. Eso es un solo caso: **memoria**,
  no regla. A *"¿qué hacés, Luma?"* dijo *"hola bueno viniste"* porque coincidió sólo en "Luma".

## Lo que falta: llevar las reglas a sus libros

Contestar a lo que él dice con las mismas reglas que vieron la genealogía:

1. **Los casos.** En sus libros, los renglones que tienen la forma de lo que él dijo (sus palabras fuera de la mitad,
   o una pariente por nitidez en el mismo lugar), cada uno con **lo que se le contestó** (el renglón siguiente).
2. **La regla.** Entre esas respuestas, lo que dicen **dos casos** con **un solo lugar que cambia**: el esqueleto de
   la respuesta y su hueco. Un caso solo es recuerdo y no alcanza.
3. **Aplicarla.** El hueco se llena con lo que cambia en la pregunta de él, o con lo suyo (lo que ella hace, su libro,
   su pintura).
4. **Explicar a la misma gente.** Si la regla deja sin explicar más casos de los que explica, va al coma con su
   contexto, y ella dice que no sabe y pregunta.
5. **Su respuesta la confirma.** Lo que ella dedujo se escribe antes, con su marca; lo que él conteste lo confirma o
   lo refuta.

⚠️ No medido todavía: si sus libros tienen dos casos de cada forma de pregunta común. Primero se mide en un banco
(una copia de su casa), después se le pregunta a ella.
