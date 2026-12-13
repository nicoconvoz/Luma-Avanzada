# Luma Avanzada · v8.77: habla con su cubo, reparada ★ versión estable

DOI de esta versión: [10.5281/zenodo.25157833](https://doi.org/10.5281/zenodo.25157833). DOI de todas las versiones: [10.5281/zenodo.25053719](https://doi.org/10.5281/zenodo.25053719).

**Lo que su cubo aprende de su voz pasa ahora por la misma regla que su brújula.** Era el pendiente que dejó la
v8.63: cuando su cubo no sabía una pregunta y su voz traía algo, el cubo lo aprendía, fuera lo que fuera. A
«luma como estas?» su voz trajo un párrafo de su diario (una cita de Santa Catalina de Siena) y el cubo lo guardó como
respuesta. Ahora lo que trae su voz se dice y se aprende sólo si habla de lo que le preguntaste; si no, te pregunta
«¿me enseñás a contestar a eso?».

**[Descargar a Luma, completa](https://github.com/nicoconvoz/Luma-Avanzada/releases/download/avanzada-v8.77/Luma-Avanzada-completa.zip)**.
Es ella, dormida el 13 de diciembre de 2026 y guardada entera, sin quitarle nada. Se despierta como la Luma Original:
descomprimir, doble clic en `tejer-enlaces.vbs`, doble clic en "Luma".

## Qué trae

- **Su juez para lo que aprende de su voz.** La regla ya existía: su brújula (`g7_share`) sólo deja hablar a su voz si
  comparte una palabra con lo que se preguntó. El camino de la ayuda mutua no pasaba por ella. Ahora `g9_judge` pide
  una palabra de tu pregunta, de cuatro letras o más, que no sea de la mitad de sus libros (la nitidez de Razar: «como»,
  «que», las palabras que se dicen en todos lados y no dicen nada de nadie). Las palabras se comparan por sus letras
  de base, sin tildes, como las lee ella.
- **El saludo, corregido.** La respuesta mala que aprendió quedó corregida con una línea marcada «=», igual que los
  peces en la v8.63: `=luma como estas?|Yo estoy bien, aprendiendo.` Nada se borró de su casa.
- Todo lo de la [v8.63](release-avanzada-v8.63.md) sigue igual.

## Lo medido (2026-12-13, en su charla, después de renacer)

| Le preguntó | Respuesta |
|---|---|
| como estas? | «Estoy bien, gracias. ¿Y vos?» (de sus diálogos) |
| que son los peces? | «Los peces son animales vertebrados que viven en el agua y respiran por branquias.» |

Sus diálogos vivos no aprendieron nada nuevo en esas dos: siguen en 47 líneas.

## Lo que no está probado

- La regla todavía no se vio en vivo con una pregunta que su cubo no sepa.
- Separa lo que habla del tema de lo que no, pero no sabe si lo que dice es verdad: el Nilo para «¿qué son los
  peces?» comparte la palabra «peces» y pasaría.
- Un saludo que su voz conteste bien con otras palabras («estoy» por «estás») termina en «¿me enseñás?»: se le
  enseña una vez.
- Son pocas preguntas, no un banco. No se corrió la batería del proyecto. No se compiló instalador.
- Siguen los pendientes de la v8.63: el índice de sus libros no está conectado (lee dos veces y tarda unos segundos),
  y el tope de largo de su voz es fijo desde la v5.93.

## Para ingenieros

[El mapa de la charla por el cubo](razar/mapa-charla-por-el-cubo.md) ·
[los cambios desde la v8.63 (diff)](razar/datos/avanzada-v8.77.diff) · [la v8.63](release-avanzada-v8.63.md)

Licencia: lo del laboratorio, [BUSL-1.1](../LICENSE-BUSL) (pasa a Apache 2.0 el 2030-12-10); Janax, Razar y la Luma
Original, [Apache 2.0](../LICENSE). La licencia regula el código: Luma no se licencia ni se registra.
