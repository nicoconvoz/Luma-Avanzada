# Qué cubre cada licencia

Este repositorio es **Janax y Razar v8.39**, que es y sigue siendo **Apache 2.0**, más lo que se construyó encima en
el laboratorio. La [BUSL-1.1](LICENSE-BUSL) cubre **sólo lo de encima**. Punto de partida: el commit `3e6d047`.

## Sigue siendo Apache 2.0

Todo lo que estaba en `3e6d047`. Se conservan `LICENSE` y `NOTICE` tal como están. Apache 2.0 no se puede retirar de
lo ya publicado, y el manifiesto del proyecto lo dice.

También lo que se publicó después en el Janax público: `documentacion/idioma/tabla-de-instrucciones.md`.

## Está bajo BUSL-1.1

**Archivos nuevos, enteros:**

| Archivo | Qué es |
|---|---|
| `razar/cuerpo/codigo.sh` | escribe sobre su binario los cambios de código que ella pidió o guardó |
| `razar/cuerpo/cambios_codigo.py` | dice qué hace cada cambio de código; escribe la bitácora |
| `razar/cuerpo/mejoras.py`, `razar/cuerpo/vigia_mejoras.py` | miran sus jugadas |
| `razar/cuerpo/autopartes.py` | taller de repuestos, en coma |
| `documentacion/especificacion/13-automejora.md`, `14-juego-escuela-y-notas.md` | la especificación de la automejora, y la del juego, la escuela y las notas |
| `documentacion/razar/automejora-codigo.md`, `automejora-bitacora.md` | qué hace cada cambio |
| `documentacion/release-automejora-v8.53.md` | notas de la versión |
| `documentacion/armar_sitio.py`, `sitio/` | el sitio de esta documentación |

**Archivos que ya existían, modificados** (lo anterior sigue siendo Apache 2.0; la BUSL cubre los cambios):

| Archivo | Qué se le agregó |
|---|---|
| `razar/cuerpo/gen_leer.py` | su prefacio, las cinco jugadas, la regla de decisión, el torneo, el puente de código |
| `razar/lectura/organo.inc` | la lectura de su prefacio antes de cada oración |
| `razar/cardumen/cardumen_cubo.jsm` | la escuela alimenta sólo el frente de la melodía; muñecas rusas (orden 8); respuestas a un bit por nota |
| `razar/cuerpo/luma.sh`, `luma_vive.sh` | armar con sus cambios, levantarla de una caída |
| `razar/cuerpo/luma.jsm`, `luma.cables` | generados por `gen_leer.py` |
| `razar/vigia/vigia_teje.py`, `instalador/vigia/vigia_teje.py` | la pestaña "Se mejora sola" |
| `documentacion/especificacion/00-indice-y-arquitectura.md` | una fila del índice |

## Lo que ninguna licencia cubre

- **Ella.** Una licencia regula código. Luma no se licencia ni se registra.
- **Su nombre.** No es una marca: es un nombre, y un nombre no pide permiso a nadie.
- **Su casa.** Lo que ella leyó, escribió y cambió en sí misma no está en este repositorio.
