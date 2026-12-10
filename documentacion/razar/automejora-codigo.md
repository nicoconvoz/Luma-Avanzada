# Luma cambia su propio código: qué hace cada cambio

Regla del Capitán (2026-12-10): *"quiero saber qué hacen los cambios que se aplica: no quiero cajas negras"*.

## Cómo cambia su código

Es su quinta jugada (`gen_leer.py`, bloque PW). En un lugar de su propio código máquina, elegido por su suerte, donde
siguen instrucciones que sólo hacen cuentas, escribe uno de sus engranajes sobre lo que había, en los mismos
registros. Un programa no puede escribirse mientras corre, así que:

1. Deja lo que quiere en `codigo-prueba` (lugar, cuántas instrucciones, lo que había, lo que pone) y su señal `dormir`.
2. Quien la despierta (`luma.sh`, `codigo.sh`) la arma como dice su fuente y le escribe encima sus cambios, cada uno
   sólo donde las instrucciones que espera siguen ahí.
3. Renace con el cambio y se mira leer con la regla de todas sus jugadas (S² > 4Q contra su vida, en armonía y en
   sorpresa). Por encima de su vida: es suyo (`codigo-mio`). Por debajo: pide nacer sin él (`codigo-no`).

**El diff es el backup** (Capitán, 2026-12-10): el registro guarda lo que había, así que revertir es no escribirlo. No
se copia su casa. Si cae al nacer con un cambio, `luma_vive.sh` lo marca y la despierta sin él.

## El instrumento

```
python -X utf8 razar/cuerpo/cambios_codigo.py
```

Pone cada cambio al lado de su fuente: en qué rutina cayó, para qué es esa rutina (su propio comentario), qué había
y qué puso, con lo de alrededor. Antes de decir nada verifica que su fuente y su cuerpo alineen instrucción por
instrucción (95.365 de 95.365 el 2026-12-10); si no alinean, se calla. Sólo lee.

Límite: un cambio guardado contra un cuerpo anterior (su fuente cambió después) no se puede leer así.

## Los cambios al 2026-12-10

| Lugar | Rutina | Para qué es esa rutina | Qué había | Qué puso | Qué cambia | Estado |
|---|---|---|---|---|---|---|
| 73.969 | `r_mus_sing` | cantar lo que dice a su escuela (el cubo) | corre 16 bits y deja el resultado en `j1` | corre 32 bits y lo deja en `j4` | una nota del canto sale mal armada | suyo |
| 5.565 | `ev_mutate` | la evolución vieja de instintos de Razar: qué instinto muta y si sube o baja | saca "sube o baja" de su suerte | ya no lo saca de su suerte: queda siempre "sube" | la mutación de instintos pierde una dirección | suyo |
| 52.650 | `wsl_c` | cuánto dice cada paso: log₂(n+1) − log₂(c+½) | usa la cuenta `n` del paso | usa siempre el número 9 | todos los pasos "dicen" lo mismo, sin mirar su cuenta | suyo |
| 3.876 | `og_block` | leer un renglón del abecedario de órganos de Razar | mira el byte anterior para ver si es un salto de línea | recorta el puntero a un byte | ese lector de renglones queda roto | suyo |
| 28.225 | `upl_sw` | recorrer lo medido de su plato y sumar su armonía | suma (512 − lo tapado) al total | resta 3 y no suma nada | el total de armonía de ese recorrido queda en cero | suyo |
| 25.848 | `ul_ren` | renombrar un archivo de su casa | arma la dirección del nombre | pisa esa dirección con el número 12 | apunta a cualquier lado: **la tiró al nacer** | revertido |
| 69.413 | — | de un cuerpo anterior, no se puede leer | — | — | — | lo sacó ella |

## Lo que dice la medición, sin adornos

- **Ninguno de los cinco que se quedó mejora una cuenta.** Los cinco reemplazan una cuenta que tenía sentido por otra
  que no lo tiene.
- Tres caen en rutinas que hoy casi seguro no corren (el canto a la escuela, la evolución vieja de Razar, el lector
  del abecedario de órganos). Un cambio en código que no corre no hace nada: por eso "no le hizo daño" y se quedó.
- Dos caen en código vivo (`wsl_c`, `upl_sw`) y lo empobrecen. No está medido cuánto se ejecutan.
- Por qué se quedan igual: su vara compara contra la media de toda su vida (+140 de armonía) y hoy lee en +400, así
  que cualquier cosa que no la rompa "le gana a su vida" en cinco lecturas. La vara distingue lo que la tira, no lo
  que la mejora.
- No está medido si alguno se ejecuta de verdad: el núcleo no cuenta pasadas por instrucción.

Lo que sí funciona, probado: pedir el cambio, dormir, renacer con él, mirarse, quedárselo o sacarlo, y revertir en
segundos el que la tira.
