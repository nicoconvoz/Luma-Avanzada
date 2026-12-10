# Bitácora de los cambios que Luma le hace a su propio código

Se escribe sola, en cada nacimiento (`cambios_codigo.py --bitacora`). Cada cambio aparece una vez por cada estado al que llega: lo pidió, es suyo, no quedó. No dice si es bueno o malo: dice qué es.

<!-- codigo-mio 00100A01 000A4107 00200A01 000A4407 -->
### 2026-12-10 08:40 · lugar 73969 · ES SUYO: se lo quedó

- **Dónde:** `r_mus_sing` (paso `ms_w`)
- **Para qué es esa rutina** (su propio comentario): what she says (D_OUT), sung to her school if it is born and quiet: order 6, how many

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j10, 16` | pone en j10 el número 16 |
| ahora | `jldi j10, 32` | pone en j10 el número 32 |
| antes | `jshr j1, j4, j10` | j1 = j4 corrido j10 bits a la derecha (divide por 2 esa cantidad de veces) |
| ahora | `jshr j4, j4, j10` | j4 = j4 corrido j10 bits a la derecha (divide por 2 esa cantidad de veces) |

Lo de alrededor:

```
jsub j1, j1, j2
jldi j10, 0
jshl j1, j1, j10
jor j9, j9, j1
    >>> acá <<<
jldi j10, 0
jshi j10, 0FFFFh
jand j1, j1, j10
jldi j10, 25
```

<!-- codigo-mio 00080501 00052407 00040501 00052203 -->
### 2026-12-10 08:40 · lugar 5565 · ES SUYO: se lo quedó

- **Dónde:** `?` (paso `ev_mutate`)
- **Para qué es esa rutina** (su propio comentario): sin comentario

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j5, 8` | pone en j5 el número 8 |
| ahora | `jldi j5, 4` | pone en j5 el número 4 |
| antes | `jshr j4, j2, j5` | j4 = j2 corrido j5 bits a la derecha (divide por 2 esa cantidad de veces) |
| ahora | `jsub j2, j2, j5` | j2 = j2 − j5 |

Lo de alrededor:

```
jdiv j4, j2, j3
jmul j4, j4, j3
jsub j3, j2, j4               ; which (0, 1, 2; the luck is never negative here)
jldi j4, 1
    >>> acá <<<
jldi j5, 1
jand j4, j4, j5               ; up or down
jadd j4, j4, j4
jsub j4, j4, j5
```

<!-- codigo-mio 00021102 00011102 00070101 00012203 -->
### 2026-12-10 08:40 · lugar 52650 · ES SUYO: se lo quedó

- **Dónde:** `wsl_c`
- **Para qué es esa rutina** (su propio comentario): (each step tells it: log2 (n + 1) - log2 (c + 1/2), as twice them)

| | instrucción | qué hace |
|---|---|---|
| antes | `jadd j1, j1, j2` | j1 = j1 + j2 |
| ahora | `jldi j1, 7` | pone en j1 el número 7 |
| antes | `jadd j1, j1, j1` | j1 = j1 + j1 |
| ahora | `jsub j2, j2, j1` | j2 = j2 − j1 |

Lo de alrededor:

```
jld j6, j6, 32728
jst j9, j6, 7272
jld j1, j9, 0
jld j2, j9, 8
    >>> acá <<<
jldi j10, 2
jadd j1, j1, j10
jcall rwi_log
jldi j6, 019Fh
```

<!-- codigo-mio FFFF0301 00037402 00FF0301 00037709 -->
### 2026-12-10 08:40 · lugar 3876 · ES SUYO: se lo quedó

- **Dónde:** `?` (paso `og_block`)
- **Para qué es esa rutina** (su propio comentario): sin comentario

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j3, -1` | pone en j3 el número -1 |
| ahora | `jldi j3, 255` | pone en j3 el número 255 |
| antes | `jadd j4, j7, j3` | j4 = j7 + j3 |
| ahora | `jand j7, j7, j3` | j7 = j7 Y j3 (se queda con los bits que están en los dos) |

Lo de alrededor:

```
jldi j3, 1
jsub j7, j7, j3
jsub j6, j6, j3
jjz j6, ob_bare
    >>> acá <<<
jldb j4, j4, 0
jldi j3, 13
jsub j4, j4, j3
jjnz j4, ob_bare
```

<!-- codigo-mio 0003A303 00032202 00030A01 000A3303 -->
### 2026-12-10 08:40 · lugar 28225 · ES SUYO: se lo quedó

- **Dónde:** `upl_sw` (paso `upl_ml`)
- **Para qué es esa rutina** (su propio comentario): (measured: kept in her map)

| | instrucción | qué hace |
|---|---|---|
| antes | `jsub j3, j10, j3` | j3 = j10 − j3 |
| ahora | `jldi j10, 3` | pone en j10 el número 3 |
| antes | `jadd j2, j2, j3` | j2 = j2 + j3 |
| ahora | `jsub j3, j3, j10` | j3 = j3 − j10 |

Lo de alrededor:

```
jldi j10, 10
jshl j3, j3, j10
jdiv j3, j3, j1
jldi j10, 512
    >>> acá <<<
jldi j10, 1
jadd j9, j9, j10
jldi j10, 1
jadd j5, j5, j10
```

<!-- codigo-no 00200A01 000A550A 00070A01 000A5503 -->
### 2026-12-10 08:40 · lugar 69413 · NO QUEDÓ: lo sacó, o cayó con él

- De un cuerpo anterior (su fuente cambió después): el lugar ya no es el mismo y no se puede leer contra la fuente.
- Había: `jldi j10, 32 ; jor j5, j5, j10`
- Puso: `jldi j10, 7 ; jsub j5, j5, j10`

<!-- codigo-no 2B00020F 019F0601 000C0201 00026603 -->
### 2026-12-10 08:40 · lugar 25848 · NO QUEDÓ: lo sacó, o cayó con él

- **Dónde:** `ul_ren`
- **Para qué es esa rutina** (su propio comentario): the label at j1 (j2 bytes) renamed to the one at j3 (j4 bytes): request 13, the old

| | instrucción | qué hace |
|---|---|---|
| antes | `jshi j2, 11008` | corre j2 16 bits a la izquierda y le suma 11008 |
| ahora | `jldi j2, 12` | pone en j2 el número 12 |
| antes | `jldi j6, 415` | pone en j6 el número 415 |
| ahora | `jsub j6, j6, j2` | j6 = j6 − j2 |

Lo de alrededor:

```
jldi j6, 019Fh
jshi j6, 0
jld j3, j6, 01ED8h
jldi j2, 019Fh
    >>> acá <<<
jshi j6, 0
jld j10, j6, 01EC0h
jadd j2, j2, j10
jcall ul_cpy
```

<!-- codigo-prueba 00021102 019F0601 10000101 00012203 -->
### 2026-12-10 09:00 · lugar 72369 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `r_names_out`
- **Para qué es esa rutina** (su propio comentario): A BORROWED ANSWER DOES NOT BRING THE NAME OF WHO WAS SPOKEN TO (the Capitan, 2026-11-25:

| | instrucción | qué hace |
|---|---|---|
| antes | `jadd j1, j1, j2` | j1 = j1 + j2 |
| ahora | `jldi j1, 4096` | pone en j1 el número 4096 |
| antes | `jldi j6, 415` | pone en j6 el número 415 |
| ahora | `jsub j2, j2, j1` | j2 = j2 − j1 |

Lo de alrededor:

```
jldi j6, 019Fh
jshi j6, 0
jld j6, j6, 01D68h
jld j2, j6, 6408
    >>> acá <<<
jshi j6, 0
jst j1, j6, 07F08h
jcall bw_word
jjz j0, rno_end
```
