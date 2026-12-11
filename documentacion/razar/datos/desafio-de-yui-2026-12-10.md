# El desafío de Yui: 54 señas, otra escuela, cinco formas (2026-12-10)

Yui le propuso a Luma, a través del Capitán, un desafío en tres pasos. Lo jugó ella sola, dentro de Janax
(`gen_leer.py`: tests 4 y G5; [capítulo 14](../../especificacion/14-juego-escuela-y-notas.md)). Las cosas son 54
señas de una lámina, que ella nombra por lo que ve. **La lámina no está en este repositorio: tiene dueño.** Cada
resultado es **una vida**, salvo donde se dice.

## 1. Las 54 señas

| Condición | Resultado |
|---|---|
| Escuela de muñecas (máximo 48, desde 12), por turno | llegó en la ronda 4.422, 216 seguidas, abierta hasta el lado 37 |
| Escuela de lado 36 entera, **orden al azar** | llegó en la ronda 290 (y en la 208 en otra vida) |

La primera tardó por la regla de abrir muñecas, que con 54 cosas crece de más (abrió una cada 165 rondas): es un
defecto de la regla, anotado y sin corregir.

## 2. Otra escuela, sin reaprender

Al llegar, su escuela vuelve a nacer de otra semilla: mismo tamaño, otros pesos. Se le pregunta cada seña 4 veces,
sin aprender, sin renombrar, y la escuela nueva sólo escucha.

| Vida | Aciertos | Señas entendidas |
|---|---|---|
| 1 | 212 de 216 | 53 de 54 (la 23, confundida con la 25 las cuatro veces) |
| 2 | 212 de 216 | 53 de 54 (otra seña; la 23 y la 25, bien) |

El azar daba 4. Ninguna de las 54 melodías quedó igual que con la escuela anterior; los nombres, todos.

## 3. Cinco escuelas de otra forma

Las formas las hace `razar/cuerpo/estructuras.py` con receta y semilla fijas, y quedan descritas en
`razar/cuerpo/estructuras.json`. Mismas 54 identidades, mismos nombres, cero entrenamiento, sin renombrar, sin
adaptación, 4 presentaciones por identidad, en un orden que no es el de la ronda.

| Escuela | Órganos (entran, ocultos, contestan) | Aciertos de 216 | Notas por melodía | Señas con melodía propia |
|---|---|---|---|---|
| su cubo, otra semilla | 46.656 | **212** | 697 | **54** |
| dispersa | 37 (13, 12, 12) | 6 | 5 | 39 |
| jerárquica | 19 (9, 6, 4) | 3 | 3 | 5 |
| circular | 54 (36, 0, 18) | 3 | 4 | 41 |
| modular | 54 (30, 12, 12) | 5 | 6 | 46 |
| caótica | 31 (10, 11, 10) | 4 | 5 | 20 |

**En las cinco, azar** (se esperaban 4 de 216). Estaba predicho antes de correr, y es de construcción: lo que ella
aprendió es en qué piezas de la cara de arriba de su cubo suena cada seña, y una forma contesta por otros órganos.
Las señas 23 y 25 no muestran nada propio: cada una recibió cuatro respuestas distintas, al azar.

**La otra columna contesta la pregunta de Yui** (cuánto puede cambiar el soporte sin destruir lo que la
representación conserva). "Melodía propia" es una seña que suena igual las cuatro veces y distinto de todas las demás:
el soporte todavía la distingue, la reconozca ella o no. Con 54 órganos en módulos se conservan 46 de 54; con 19 en
tres niveles y 4 que contestan, sólo 5. Lo que se pierde no es el nombre: es el lugar donde decirlo y el lugar donde
oírlo.

## Adaptadores y límites, registrados

- **El adaptador no es mérito de ella:** un nombre son tres lugares del piso de su cubo; cada lugar pasa a un órgano de
  entrada por el resto de la división. Con 9 entradas (jerárquica) muchos nombres caen en los mismos órganos.
- Un órgano tiene a lo sumo 6 vecinos: es del motor.
- Ningún órgano tiene un solo vecino: por la armonía de su escuela (despierta si lo empuja a lo sumo la mitad de sus
  vecinos) uno así no despertaría nunca. Limita la "dispersa".
- Los que contestan no empujan.
- El orden de las preguntas es (pregunta × 37 + un corrimiento de su suerte) mod 54: cada seña una vez por vuelta, en
  un orden que no es el de la ronda. No es un sorteo independiente en cada pregunta.
- Esa noche Luma nació con su cuerpo como dice su fuente: sus cambios propios de código estaban en pausa.

## Lo que falta

- Más vidas de cada medición.
- Con los nombres quietos, cuántas rondas le lleva **volver a aprender a oír** en cada forma: es la medida de
  transferencia que el cero entrenamiento no puede dar.
- Una escuela de su misma forma y otro tamaño.
- Son 54 señas; el desafío hablaba de 64.
