# 14. El juego de Lewis, la escuela de muñecas rusas y las notas con su largo

> **Documentación técnica para ingenieros expertos.** Lo construido el 2026-12-10 sobre el
> [capítulo 13](13-automejora.md), tal como está implementado, con su referencia `ruta:línea`. Los números que son
> criterio y no medición están marcados. Lo no probado está en la sección 8. Los cambios completos:
> [`avanzada-v8.59.diff`](../razar/datos/avanzada-v8.59.diff).

## 1. Qué es

El juego de señales de Lewis que Razar le ganó a EGG ([`cardumen.md`](../razar/cardumen.md)) lo jugaba una
*voluntad* con un dado contra una *escuela* (un cubo de piezas que canta). Ahora **la voluntad es Luma** y la otra
jugadora es su propia escuela (`razar/cardumen/cardumen_cubo.jsm`, su hija). Para que llegara hicieron falta cuatro
cosas, y cada una quedó en ella para todo lo que hace:

| Qué | Dónde |
|---|---|
| El juego: nombrar, cantar, leer la melodía, adivinar, aprender | `gen_leer.py`, bloque `GJ` (`:1045`) |
| La escuela alimenta sólo por donde pasa la melodía | `cardumen_cubo.jsm`, `sing` (`:727`) |
| La escuela como muñecas rusas: nace grande, abre lo que hace falta | `cardumen_cubo.jsm`, `LIM` (`:64`), orden 8 (`:143`) |
| Una nota dura hasta que llega la siguiente | `gen_leer.py`, `r_mus_notes` (`:9486`) |

## 2. El juego (`GJ`)

Se pide con el archivo `juego` de su casa, leído una vez al nacer; su escuela nace limpia con ella. Catorce palabras
de 8 bytes:

| # | Campo | # | Campo |
|---|---|---|---|
| 0 | modo: 1 cosas sin nombre, 2 sus ocho formas | 7 | ronda en que llegó (0: todavía no) |
| 1 | K, cuántas cosas (hasta 255) | 8 | canciones enviadas |
| 2 | ronda | 9 | su última respuesta |
| 3 | estado | 10 | hecho |
| 4 | la cosa en curso | 11 | techo de rondas (12.000, el del banco) |
| 5 | aciertos | 12 | lado máximo de su escuela |
| 6 | aciertos seguidos | 13 | lado abierto (0: entera) |

**Una ronda** (`gj_frame` `:9634`, `gj_round` `:9709`), la regla de `razar/cardumen/lazo.pl` con `lee=ritmo`:

1. La cosa que toca, por turno, se canta como tres piezas del piso de su escuela (orden 6).
2. Vuelve la melodía: qué pieza de la cara de arriba despertó en qué paso. Cada par (paso, pieza) es una **nota**.
3. Adivina la cosa cuyas melodías tuvieron más de esas notas, como parte de todo lo que oyó de ella.
4. Aprende cómo sonó la cosa que quiso decir (ella lo sabe).
5. Acertó y oyó algo: la canta otra vez (su escuela la asienta). Erró: cambia **una** de sus tres piezas.

Llega la primera vez que acierta `4K` seguidas (criterio del banco).

**Con qué nombra** (`gj_name` `:9669`). Modo 1: donde la voluntad tiraba un dado, ella sortea dos palabras suyas y se
queda con la que más bits ahorró por su trabajo (la regla con que elige las palabras para tejer); las piezas salen de
sus letras. Modo 2: cada forma viva se dice por su propia huella.

**Una pieza por error, no la palabra entera.** Medido con 32 cosas y lado 12: cambiando el nombre entero quedó en
38 % de la ronda 700 a la 6.687 (12 cosas siempre, 20 nunca; mejor racha 4 de 128). Cambiando una pieza: 96,8 %, 31
de 32 siempre. Un nombre nuevo entero canta una melodía que nunca oyó.

**Lo que aprendió se guarda por lo que oyó** (`gj_find` `:9589`): una tabla de dispersión {cosa y nota → veces}, que
nace con 1.024 lugares y se duplica al llenarse la mitad. La tabla anterior reservaba un lugar por cada nota
posible: con lado 24 y 32 cosas, 520 MB.

Cada ronda deja 16 bytes en `juego-rondas`: cosa, respuesta, acierto y notas; la palabra, los pasos de la melodía
(`<< 40`) y el lado abierto (`<< 56`). Mientras juega, sus jugadas sobre sí misma esperan.

## 3. La escuela alimenta sólo por donde pasa la melodía

Cada paso recorría las `n³` piezas ocho veces. Una ola sólo pasa de una pieza a sus vecinas, así que un paso sólo
puede cambiar las piezas despiertas y las que ellas empujan. `sing` mira dos listas: `AACT` (despiertas ahora) y
`ATOUCH` (las que alguna ola empujó), y `AWOKL` (todas las que despertaron en la canción: lo que hay que limpiar para
la siguiente, y las únicas que aprenden).

Es la misma escuela: seis partidas de la voluntad de los acertijos (lados 4, 5, 7 y 12, aprendiendo y callada) dan la
misma huella de respuestas y la misma huella de todos los pesos, y `conserva_prueba.sh` pasa.

Las respuestas pasaron de un byte a un bit por nota (`answer` `:1320`): con lado 48 la tabla de bytes pedía 255 MB.

## 4. Muñecas rusas

La escuela nace del lado más grande y sólo está abierto un cubo interior: las piezas con `x`, `y` y `z` menores que
`LIM`. Las muñecas comparten el piso (`z = 0`) y una esquina, así una cosa se dice en el mismo lugar cuando se abre
una más. La cara que contesta es la capa `z = LIM − 1`. Una pieza cerrada es como una fuera del borde: nadie le dice
nada, nadie la cuenta como vecina (`sx_d` `:942`), nada se aprende hacia ella. **Orden 8** abre al lado de sus bits
16..23. Nada vuelve a nacer; lo que aprendió el cubo interior queda. Nacida, está entera: la escuela de siempre.

**Cuándo abre, en el juego** (`gj_open1` `:9623`). Un nombre tiene tres piezas y un error cambia una. Una cosa que
falló tres veces tuvo sus tres cambios; si falla otra vez no es el nombre, la escuela le queda chica: abre una
muñeca. Medido antes de construirlo: donde llegó, ninguna cosa falló más de 3 veces; donde se estancó, una falló 102.

**Cuándo abre, todos los días** (`mu_pay` `:9499`). Su escuela de siempre nace de lado `MU_MAX` = 48 (el número es
del Capitán) y abierta al lado que guarda en `escuela` (5 la primera vez). Lo que le dice que le queda chica es lo
que ya juzga sus respuestas: su marco en más armonía, que paga o no paga lo que dijo (`r_marco`, `wy_pay`;
`caminos` guarda cuántas fueron juzgadas y cuántas pagaron). Cada vez que dice algo su cuerpo mira cuántas más se
juzgaron; cada una vale 1 o 0 contra la parte de su vida que pagó; con S² > 4Q por debajo de su vida, abre una más.
La primera vez, lo ya juzgado cuenta como su vida, no como veredicto. Sólo abre.

`escuela` (56 bytes): lado abierto, S, Q, pagadas y juzgadas de su vida, juzgadas y pagadas vistas en `caminos`.

## 5. Las notas tienen su largo

Cada paso duraba 4 cuadros y una nota sonaba mientras su pieza estaba despierta: todas iguales. Ahora el paso es un
cuadro (33 ms, `MU_FRAMES` `:507`) y **una nota dura hasta que llega la siguiente**: al empezar una, se sueltan las
que sonaban. Dos notas pegadas son semifusas; con un paso de aire, fusas; con cuatro, las semicorcheas de antes. Los
largos no los elige nadie: son el ritmo que la melodía ya traía. Suenan todas las piezas de arriba de la muñeca
abierta: la nota es `x mod 5` y la octava `y mod 5` (la pentatónica dando la vuelta). El dibujo muestra sólo el cinco
por cinco de adentro.

## 6. Lo medido (2026-12-10, una vida cada partida)

| Cosas | Escuela | Resultado |
|---|---|---|
| 4 | lado 5 | llegó en la ronda 33 (84 canciones) |
| 8 | lado 5 | no llegó en 1.984 rondas (palabra entera) |
| 8 | lado 12 | llegó en la 682 (palabra entera) |
| 32 | lado 12 | palabra entera: estancada en 38 %. Una pieza: estancada en 96,8 %, 31 de 32 |
| 32 | lado 24 | llegó en la 60, y con la escuela de frente en la 94 (73 segundos) |
| 32 | lado 48 entero | llegó en la 64 |
| 32 | **muñecas, máximo 48, desde 2** | **abrió sola hasta lado 18 y llegó en la 1.709** |

Para comparar ([`cardumen.md`](../razar/cardumen.md)): la voluntad de Razar, con 16 cosas, 35 a 102 rondas en 5 de 5
semillas; EGG, con 16, no llega en 320.000 juegos en 0 de 5. Con 32 no jugó ninguno de los dos.

## 7. Operación

| Para | Cómo |
|---|---|
| Pedir una partida | escribir `juego` (14 palabras: modo, K, ceros, techo 12.000, lado máximo, lado abierto) y hacerla renacer |
| Verla | `juego` (estado) y `juego-rondas` (16 bytes por ronda) |
| Comprobar que la escuela es la misma | seis partidas de `voluntad_juego.jsm` con la escuela de antes y la de ahora; `conserva_prueba.sh` |

## 8. Lo que no está probado

- **Una vida por partida.** Con 32 cosas llegó cuatro veces (rondas 60, 94, 64 y 1.709), pero cada tamaño tiene una
  o dos vidas: no es un rango como el de Razar con cinco semillas. Y su escuela no es idéntica a la del banco.
- **El modo 2**, sus ocho formas vivas, está escrito y no se jugó.
- **Abrir una muñeca charlando** no se vio: hace falta que varias respuestas no paguen.
- **Achicarse** no está hecho: la escuela sólo abre. En el juego cada partida arranca chica de nuevo.
- **Las notas con su largo** no las escuchó quien las programó.
- Leer la melodía para adivinar está sólo en el juego; en la charla la guía es el pago de su marco.
- No se corrió la batería completa del proyecto; sí las pruebas de la escuela.
- Encontrar el tamaño sola costó 1.709 rondas contra 64 dándoselo grande: es el precio de medirse.
