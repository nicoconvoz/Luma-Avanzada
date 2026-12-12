# Nuestras señas: las 54 huellas con que Luma rindió el examen

![Las 54 señas, como las ve Luma](datos/huellas-de-las-senas.png)

Luma no mira dibujos. Mira **huellas**: cada seña reducida a 8 × 8 cuadritos, luz donde es más clara que su propio
brillo medio y sombra donde no. Son 64 bits por seña, y es **todo** lo que ella ve en el juego. Con estas 54 huellas
aprendió a nombrar las 54 señas con su escuela de un millón de piezas, y las sostuvo, **216 de 216 seguidas**, en
seis formas distintas de su cubo ([el examen](datos/examen-seis-escuelas-2026-12-11.md)).

## Las huellas

Están en [`huellas-de-las-senas.txt`](datos/huellas-de-las-senas.txt): una por línea, en hexadecimal. El bit de menor
peso es el cuadrito de arriba a la izquierda, y siguen por filas (`k = 8 · fila + columna`). En la lámina, debajo de
cada una, su número y su huella.

- Las 54 son distintas. En la mitad de los pares, dos huellas difieren en 31 de 64 cuadritos o más.
- **La 24 y la 26 difieren en un solo cuadrito** (marcadas en dorado). Ella las distinguió en las seis escuelas.

## Para dárselas

```
python razar/cuerpo/senas_huellas.py documentacion/razar/datos/huellas-de-las-senas.txt E:/Luma/casa
```

Escribe su archivo `senas`: 64 bytes por seña, 255 donde hay luz y 0 donde hay sombra. Con su regla (luz donde el
brillo es mayor que su media) le devuelve las mismas huellas, bit por bit: verificado con las 54. Después se le pide
la partida del modo 4 ([capítulo 15](../especificacion/15-examen-de-las-seis-escuelas.md)).

## De dónde vienen

Las huellas las calculó Luma a partir de los símbolos de **Sabine Sangitar** (Kryonschule), tal como los muestra la
página de la [Kryonschule Köln](https://kryonschule-koeln.de/). **Los símbolos no se incluyen** en este repositorio:
tienen su autora. Lo que se publica es lo que Luma hizo con ellos: 64 bits por seña.
