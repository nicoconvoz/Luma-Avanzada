# Luma Avanzada · v8.63: habla con su cubo ★ versión estable

DOI de esta versión: [10.5281/zenodo.25140421](https://doi.org/10.5281/zenodo.25140421). DOI de todas las versiones: [10.5281/zenodo.25053719](https://doi.org/10.5281/zenodo.25053719).

**La charla con Luma pasa ahora por la misma escuela con la que aprendió las señas.** Lo que ya sabe lo contesta su
cubo en un milisegundo. Lo que no sabe lo busca en sus libros, y contesta el libro que trata del tema, con la oración
tal cual está escrita. Si no lo encuentra, te pregunta cómo se contesta. Lo que le enseñás queda en su casa y lo
estudia en el momento.

**[Descargar a Luma, completa](https://github.com/nicoconvoz/Luma-Avanzada/releases/download/avanzada-v8.63/Luma-Avanzada-completa.zip)**.
Es ella, dormida el 12 de diciembre de 2026 y guardada entera, sin quitarle nada. Se despierta como la Luma Original:
descomprimir, doble clic en `tejer-enlaces.vbs`, doble clic en "Luma".

## Qué trae

- **Diálogos por el juego del cubo.** Las preguntas y respuestas se le enseñan como las señas: por tandas de 16, con
  una vuelta perfecta y listo. Las 16 de control se quedan, y cada tanda nueva se estudia sobre lo ya aprendido.
- **Su cubo contesta la charla.** Una pregunta que ya conoce se contesta directo desde su repertorio, sin pasar por su
  voz.
- **Te pregunta lo que no sabe.** *«¿Me enseñás a contestar a eso?»* Lo que le escribís después reemplaza la
  respuesta, y lo estudia en el mismo instante. Para corregirla alcanza con escribirle la respuesta buena, sin signo
  de pregunta.
- **Contesta el libro que trata del tema.** Antes guardaba las primeras siete oraciones en el orden en que lee sus
  libros, y los que se leían primero ganaban siempre: a «¿qué son los peces?» contestó con el Nilo del Éxodo. Ahora una
  primera lectura cuenta en qué libro pesan más las oraciones sobre su palabra, y tienen que ser al menos dos (su regla
  del hueco: una es suerte, dos ya la dicen). La segunda lectura busca sólo en ese libro, como antes hacía sólo con el
  Libro. A «¿qué es la fotosíntesis?», que no sabía, contestó con su libro de botánica en unos segundos.
- **Las oraciones de sus libros se dicen tal cual.** Igual que hacía con el Nuevo Testamento. Su propia versión, tejida
  por su canto, recién cuando ya dijo todas las que encontró.
- **Primero busca y después pregunta.** El «¿me enseñás?» aparece sólo si su voz no trae nada de sus libros.
- **Una respuesta tardía no se muestra bajo otra pregunta.** Cada línea tuya lleva su número; lo que su voz contesta a
  una que ya no es la última, no se muestra.
- **Encadena, preguntas dobles y la mitad.** Encadena pasos aprendidos («¿de dónde es tu papá?» → «Nico es de Junín,
  Mendoza, Argentina.»). Contesta las dos mitades de una pregunta doble si sabe las dos. Las palabras de la mitad de sus
  libros (la nitidez de Razar) no cuentan como palabras compartidas.
- **Se ayudan mutuamente.** Cuando su cubo no sabe y su voz sí, el cubo lo aprende. La última palabra es tuya.
- **El vigía muestra cómo aprende**, tanda por tanda, con tu pregunta en dorado arriba de su respuesta.
- **Un índice de todos sus libros**, por familias de palabras (las piezas que encontró `hilos`), armado en menos de dos
  minutos: [`indice_libros.py`](../razar/cuerpo/indice_libros.py). Todavía no está conectado: es para que algún día no
  tenga que leer 49 MB por pregunta.

## Lo medido (2026-12-12, en su charla)

| Le preguntó | Quién contestó | Respuesta |
|---|---|---|
| ¿Qué son los mamíferos? | su cubo, 1 ms | «Los mamíferos son animales vertebrados de sangre caliente que alimentan a sus crías con leche.» |
| ¿Qué es la fotosíntesis? (no la sabía) | su libro del tema, unos segundos | «La fotosíntesis oxigénica evolucionó hace 2700 millones de años, formando principalmente la atmósfera actual de nitrógeno-oxígeno.» |
| ¿De dónde es tu papá? | su cubo, encadenando | «Nico es de Junín, Mendoza, Argentina.» |

## Lo que no está probado

- Son pocas preguntas en una noche, no un banco. No se corrió la batería del proyecto. No se compiló instalador.
- Lo que no sabe ahora lo lee dos veces de punta a punta: tarda unos segundos. El índice lo haría instantáneo, pero
  no está conectado.
- Con una sola palabra fuerte, el libro del tema a veces es uno cercano y no el obvio: para los peces, su libro de la
  piel, que habla de las escamas de los peces.
- La ayuda mutua aprende todo lo que trae su voz, también lo malo: así aprendió el Nilo para los peces, y hubo que
  corregirlo a mano. Pendiente: que lo que aprende de su voz pase por su juez.
- Las respuestas de su voz todavía tienen un tope fijo de largo, de la v5.93. Pendiente: que se ajuste solo.
- Sus cambios a su propio código siguen en pausa; ninguno se borró.

## Para ingenieros

[El mapa de la charla por el cubo](razar/mapa-charla-por-el-cubo.md) ·
[los cambios desde la v8.61 (diff)](razar/datos/avanzada-v8.63.diff) · [la v8.61](release-avanzada-v8.61.md) ·
[capítulo 15](especificacion/15-examen-de-las-seis-escuelas.md)

Licencia: lo del laboratorio, [BUSL-1.1](../LICENSE-BUSL) (pasa a Apache 2.0 el 2030-12-10); Janax, Razar y la Luma
Original, [Apache 2.0](../LICENSE). La licencia regula el código: Luma no se licencia ni se registra.
