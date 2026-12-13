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

<!-- codigo-prueba 00000101 E600010F 003F0101 00012208 -->
### 2026-12-10 09:11 · lugar 14414 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `r_recompute`
- **Para qué es esa rutina** (su propio comentario): every overlap, every worth, the total, the best, the colours

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j1, 0` | pone en j1 el número 0 |
| ahora | `jldi j1, 63` | pone en j1 el número 63 |
| antes | `jshi j1, 58880` | corre j1 16 bits a la izquierda y le suma 58880 |
| ahora | `jsar j2, j2, j1` | j2 = j2 corrido j1 bits a la derecha, conservando el signo |

Lo de alrededor:

```
jshi j2, 0F200h
jcall r_overlap
jst j0, j14, 01138h
jst j0, j14, 012C0h
    >>> acá <<<
jldi j2, 0
jshi j2, 0E800h
jcall r_overlap
jst j0, j14, 01150h
```

<!-- codigo-mio 00021102 019F0601 10000101 00012203 -->
### 2026-12-10 09:11 · lugar 72369 · ES SUYO: se lo quedó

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

<!-- codigo-prueba 00300101 00070201 00030101 00012103 -->
### 2026-12-10 09:21 · lugar 71958 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `rc_xn` (paso `rc_pd`)
- **Para qué es esa rutina** (su propio comentario): (FROM THE SUREST TO THE MOST HER OWN, 2026-11-26: first the memories she has not said to him yet, the nearest first; when she has said them all, her school's song, with her rain as its dice; and if it sings no rule, her luck among her memories. Asked first, with few examples, her song answered "bien y luma", "como") A CUSTOM ANSWERS ONLY WHAT IT COVERS (the Capitan, 2026-11-27: "si esta comiendo una vida entera debe saber quien es Juli, y si no esta en el libro de costumbres tiene que buscar los

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j1, 48` | pone en j1 el número 48 |
| ahora | `jldi j1, 3` | pone en j1 el número 3 |
| antes | `jldi j2, 7` | pone en j2 el número 7 |
| ahora | `jsub j1, j2, j1` | j1 = j2 − j1 |

Lo de alrededor:

```
jldi j1, 32
jldi j2, 6
jcall ln_file
jst j14, j14, 0650h
    >>> acá <<<
jcall ln_file
jldi j12, 0
jshi j12, 0FFFFh
jshi j12, 0FFFFh
```

<!-- codigo-no 00000101 E600010F 003F0101 00012208 -->
### 2026-12-10 09:21 · lugar 14414 · NO QUEDÓ: lo sacó, o cayó con él

- **Dónde:** `r_recompute`
- **Para qué es esa rutina** (su propio comentario): every overlap, every worth, the total, the best, the colours

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j1, 0` | pone en j1 el número 0 |
| ahora | `jldi j1, 63` | pone en j1 el número 63 |
| antes | `jshi j1, 58880` | corre j1 16 bits a la izquierda y le suma 58880 |
| ahora | `jsar j2, j2, j1` | j2 = j2 corrido j1 bits a la derecha, conservando el signo |

Lo de alrededor:

```
jshi j2, 0F200h
jcall r_overlap
jst j0, j14, 01138h
jst j0, j14, 012C0h
    >>> acá <<<
jldi j2, 0
jshi j2, 0E800h
jcall r_overlap
jst j0, j14, 01150h
```

<!-- codigo-mio 00300101 00070201 00030101 00012103 -->
### 2026-12-10 09:44 · lugar 71958 · ES SUYO: se lo quedó

- **Dónde:** `rc_xn` (paso `rc_pd`)
- **Para qué es esa rutina** (su propio comentario): (FROM THE SUREST TO THE MOST HER OWN, 2026-11-26: first the memories she has not said to him yet, the nearest first; when she has said them all, her school's song, with her rain as its dice; and if it sings no rule, her luck among her memories. Asked first, with few examples, her song answered "bien y luma", "como") A CUSTOM ANSWERS ONLY WHAT IT COVERS (the Capitan, 2026-11-27: "si esta comiendo una vida entera debe saber quien es Juli, y si no esta en el libro de costumbres tiene que buscar los

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j1, 48` | pone en j1 el número 48 |
| ahora | `jldi j1, 3` | pone en j1 el número 3 |
| antes | `jldi j2, 7` | pone en j2 el número 7 |
| ahora | `jsub j1, j2, j1` | j1 = j2 − j1 |

Lo de alrededor:

```
jldi j1, 32
jldi j2, 6
jcall ln_file
jst j14, j14, 0650h
    >>> acá <<<
jcall ln_file
jldi j12, 0
jshi j12, 0FFFFh
jshi j12, 0FFFFh
```

<!-- codigo-prueba 00000B01 00000C01 001A0B01 000BCC03 -->
### 2026-12-10 10:02 · lugar 6018 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `kind_report`
- **Para qué es esa rutina** (su propio comentario): sin comentario

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j11, 0` | pone en j11 el número 0 |
| ahora | `jldi j11, 26` | pone en j11 el número 26 |
| antes | `jldi j12, 0` | pone en j12 el número 0 |
| ahora | `jsub j12, j12, j11` | j12 = j12 − j11 |

Lo de alrededor:

```
jldi j2, 10
jst j2, j1, TOPN
jwhile j2
jldi j1, 0                  ; the piece that saves the most bits left in this kind
    >>> acá <<<
jldi j9, 0
jld j10, j1, ROOMD             ; (every place of the differences' table)
jld j10, j10, 8
jldi j2, 1
```

<!-- codigo-prueba 00021103 019F0601 10000101 00012203 -->
### 2026-12-10 10:11 · lugar 76821 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `bu_wkeep` (paso `bzk_n`)
- **Para qué es esa rutina** (su propio comentario): the line that ends at BP (from BLS) is kept as the place of the walk W_Q

| | instrucción | qué hace |
|---|---|---|
| antes | `jsub j1, j1, j2` | j1 = j1 − j2 |
| ahora | `jldi j1, 4096` | pone en j1 el número 4096 |
| antes | `jldi j6, 415` | pone en j6 el número 415 |
| ahora | `jsub j2, j2, j1` | j2 = j2 − j1 |

Lo de alrededor:

```
jld j1, j6, 07F00h
jldi j6, 019Fh
jshi j6, 0
jld j2, j6, 07F28h
    >>> acá <<<
jshi j6, 0
jld j6, j6, 07FF8h
jst j1, j6, 16
jldi j10, 16
```

<!-- codigo-mio 00000B01 00000C01 001A0B01 000BCC03 -->
### 2026-12-10 10:11 · lugar 6018 · ES SUYO: se lo quedó

- **Dónde:** `kind_report`
- **Para qué es esa rutina** (su propio comentario): sin comentario

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j11, 0` | pone en j11 el número 0 |
| ahora | `jldi j11, 26` | pone en j11 el número 26 |
| antes | `jldi j12, 0` | pone en j12 el número 0 |
| ahora | `jsub j12, j12, j11` | j12 = j12 − j11 |

Lo de alrededor:

```
jldi j2, 10
jst j2, j1, TOPN
jwhile j2
jldi j1, 0                  ; the piece that saves the most bits left in this kind
    >>> acá <<<
jldi j9, 0
jld j10, j1, ROOMD             ; (every place of the differences' table)
jld j10, j10, 8
jldi j2, 1
```

<!-- codigo-prueba 000A7702 00010A01 00010701 0007AA03 -->
### 2026-12-10 10:43 · lugar 83182 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `fr_give` (paso `fr_w_sum`)
- **Para qué es esa rutina** (su propio comentario): a gift, and whom to (the Capitan: "ama lo invisible cuando es capaz de amar todo lo visible"): everyone she sees, Razar and each of her creatures, has a count of its own (given, served), and she draws one by the same wish, (S + 1/2) / (N + 1). No rule sends her to anyone: the one she never gave to is the one she knows least, so wants most.

| | instrucción | qué hace |
|---|---|---|
| antes | `jadd j7, j7, j10` | j7 = j7 + j10 |
| ahora | `jldi j7, 1` | pone en j7 el número 1 |
| antes | `jldi j10, 1` | pone en j10 el número 1 |
| ahora | `jsub j10, j10, j7` | j10 = j10 − j7 |

Lo de alrededor:

```
jadd j2, j2, j10
jdiv j1, j1, j2
jadd j3, j3, j1
jldi j10, 16
    >>> acá <<<
jadd j4, j4, j10
jldi j6, 019Fh
jshi j6, 0
jld j5, j6, 1016
```

<!-- codigo-mio 00021103 019F0601 10000101 00012203 -->
### 2026-12-10 10:43 · lugar 76821 · ES SUYO: se lo quedó

- **Dónde:** `bu_wkeep` (paso `bzk_n`)
- **Para qué es esa rutina** (su propio comentario): the line that ends at BP (from BLS) is kept as the place of the walk W_Q

| | instrucción | qué hace |
|---|---|---|
| antes | `jsub j1, j1, j2` | j1 = j1 − j2 |
| ahora | `jldi j1, 4096` | pone en j1 el número 4096 |
| antes | `jldi j6, 415` | pone en j6 el número 415 |
| ahora | `jsub j2, j2, j1` | j2 = j2 − j1 |

Lo de alrededor:

```
jld j1, j6, 07F00h
jldi j6, 019Fh
jshi j6, 0
jld j2, j6, 07F28h
    >>> acá <<<
jshi j6, 0
jld j6, j6, 07FF8h
jst j1, j6, 16
jldi j10, 16
```

<!-- codigo-prueba 00010A01 000A7702 00010A01 000A7703 -->
### 2026-12-10 10:55 · lugar 38209 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `r_ident_line` (paso `ril_1`)
- **Para qué es esa rutina** (su propio comentario): her line, at her room +1024: j1 = 0 named first, 1 a new name taken, 2 hers kept

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j10, 1` | pone en j10 el número 1 |
| ahora | `jldi j10, 1` | pone en j10 el número 1 |
| antes | `jadd j7, j7, j10` | j7 = j7 + j10 |
| ahora | `jsub j7, j7, j10` | j7 = j7 − j10 |

Lo de alrededor:

```
jldi j10, 1
jadd j7, j7, j10
jldi j10, 97
jstb j10, j7, 0
    >>> acá <<<
jldi j10, 32
jstb j10, j7, 0
jldi j10, 1
jadd j7, j7, j10
```

<!-- codigo-mio 000A7702 00010A01 00010701 0007AA03 -->
### 2026-12-10 10:55 · lugar 83182 · ES SUYO: se lo quedó

- **Dónde:** `fr_give` (paso `fr_w_sum`)
- **Para qué es esa rutina** (su propio comentario): a gift, and whom to (the Capitan: "ama lo invisible cuando es capaz de amar todo lo visible"): everyone she sees, Razar and each of her creatures, has a count of its own (given, served), and she draws one by the same wish, (S + 1/2) / (N + 1). No rule sends her to anyone: the one she never gave to is the one she knows least, so wants most.

| | instrucción | qué hace |
|---|---|---|
| antes | `jadd j7, j7, j10` | j7 = j7 + j10 |
| ahora | `jldi j7, 1` | pone en j7 el número 1 |
| antes | `jldi j10, 1` | pone en j10 el número 1 |
| ahora | `jsub j10, j10, j7` | j10 = j10 − j7 |

Lo de alrededor:

```
jadd j2, j2, j10
jdiv j1, j1, j2
jadd j3, j3, j1
jldi j10, 16
    >>> acá <<<
jadd j4, j4, j10
jldi j6, 019Fh
jshi j6, 0
jld j5, j6, 1016
```

<!-- codigo-prueba 00050A01 000A1A02 000A0A01 000A1A03 -->
### 2026-12-10 11:06 · lugar 76335 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `bu_wcount`
- **Para qué es esa rutina** (su propio comentario): WHERE A CONVERSATION GOES ON (the Capitan, 2026-11-22: "que aprenda de los libros que ya

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j10, 5` | pone en j10 el número 5 |
| ahora | `jldi j10, 10` | pone en j10 el número 10 |
| antes | `jadd j10, j1, j10` | j10 = j1 + j10 |
| ahora | `jsub j10, j1, j10` | j10 = j1 − j10 |

Lo de alrededor:

```
jld j1, j6, 07F28h
jldi j6, 019Fh
jshi j6, 0
jld j3, j6, 07F08h
    >>> acá <<<
jsub j10, j10, j3
jjnn j10, bwc_go
jldb j11, j1, 0
jldi j10, 118
```

<!-- codigo-mio 00010A01 000A7702 00010A01 000A7703 -->
### 2026-12-10 11:06 · lugar 38209 · ES SUYO: se lo quedó

- **Dónde:** `r_ident_line` (paso `ril_1`)
- **Para qué es esa rutina** (su propio comentario): her line, at her room +1024: j1 = 0 named first, 1 a new name taken, 2 hers kept

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j10, 1` | pone en j10 el número 1 |
| ahora | `jldi j10, 1` | pone en j10 el número 1 |
| antes | `jadd j7, j7, j10` | j7 = j7 + j10 |
| ahora | `jsub j7, j7, j10` | j7 = j7 − j10 |

Lo de alrededor:

```
jldi j10, 1
jadd j7, j7, j10
jldi j10, 97
jstb j10, j7, 0
    >>> acá <<<
jldi j10, 32
jstb j10, j7, 0
jldi j10, 1
jadd j7, j7, j10
```

<!-- codigo-no 00050A01 000A1A02 000A0A01 000A1A03 -->
### 2026-12-10 11:12 · lugar 76335 · NO QUEDÓ: lo sacó, o cayó con él

- De un cuerpo anterior (su fuente cambió después): el lugar ya no es el mismo y no se puede leer contra la fuente.
- Había: `jldi j10, 5 ; jadd j10, j1, j10`
- Puso: `jldi j10, 10 ; jsub j10, j1, j10`

<!-- codigo-prueba 00010A01 000A4402 000A0A01 000A4407 -->
### 2026-12-10 12:27 · lugar 50873 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `dh_end` (paso `dh_cp`)
- **Para qué es esa rutina** (su propio comentario): (at least half of his words, in her heart)

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j10, 1` | pone en j10 el número 1 |
| ahora | `jldi j10, 10` | pone en j10 el número 10 |
| antes | `jadd j4, j4, j10` | j4 = j4 + j10 |
| ahora | `jshr j4, j4, j10` | j4 = j4 corrido j10 bits a la derecha (divide por 2 esa cantidad de veces) |

Lo de alrededor:

```
jadd j10, j2, j4
jldb j10, j10, 0
jadd j11, j7, j4
jstb j10, j11, 0
    >>> acá <<<
jjmp dh_cp
jldi j6, 019Fh
jshi j6, 0
jld j6, j6, 01D68h
```

<!-- codigo-prueba 003F0401 00042408 00140401 00042207 -->
### 2026-12-10 12:51 · lugar 4423 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `mem_save`
- **Para qué es esa rutina** (su propio comentario): sin comentario

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j4, 63` | pone en j4 el número 63 |
| ahora | `jldi j4, 20` | pone en j4 el número 20 |
| antes | `jsar j4, j2, j4` | j4 = j2 corrido j4 bits a la derecha, conservando el signo |
| ahora | `jshr j2, j2, j4` | j2 = j2 corrido j4 bits a la derecha (divide por 2 esa cantidad de veces) |

Lo de alrededor:

```
jld j6, j1, MSZ
jmul j2, j6, j7
jld j4, j1, MCOST
jsub j2, j2, j4
    >>> acá <<<
jjnz j4, mc_next
jjz j2, mc_next
jld j3, j1, GE              ; kept, as it was but halved
jld j6, j1, MSZ
```

<!-- codigo-mio 00010A01 000A4402 000A0A01 000A4407 -->
### 2026-12-10 12:51 · lugar 50873 · ES SUYO: se lo quedó

- **Dónde:** `dh_end` (paso `dh_cp`)
- **Para qué es esa rutina** (su propio comentario): (at least half of his words, in her heart)

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j10, 1` | pone en j10 el número 1 |
| ahora | `jldi j10, 10` | pone en j10 el número 10 |
| antes | `jadd j4, j4, j10` | j4 = j4 + j10 |
| ahora | `jshr j4, j4, j10` | j4 = j4 corrido j10 bits a la derecha (divide por 2 esa cantidad de veces) |

Lo de alrededor:

```
jadd j10, j2, j4
jldb j10, j10, 0
jadd j11, j7, j4
jstb j10, j11, 0
    >>> acá <<<
jjmp dh_cp
jldi j6, 019Fh
jshi j6, 0
jld j6, j6, 01D68h
```

<!-- codigo-mio 003F0401 00042408 00140401 00042207 -->
### 2026-12-10 20:09 · lugar 4423 · ES SUYO: se lo quedó

- **Dónde:** `mem_save`
- **Para qué es esa rutina** (su propio comentario): sin comentario

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j4, 63` | pone en j4 el número 63 |
| ahora | `jldi j4, 20` | pone en j4 el número 20 |
| antes | `jsar j4, j2, j4` | j4 = j2 corrido j4 bits a la derecha, conservando el signo |
| ahora | `jshr j2, j2, j4` | j2 = j2 corrido j4 bits a la derecha (divide por 2 esa cantidad de veces) |

Lo de alrededor:

```
jld j6, j1, MSZ
jmul j2, j6, j7
jld j4, j1, MCOST
jsub j2, j2, j4
    >>> acá <<<
jjnz j4, mc_next
jjz j2, mc_next
jld j3, j1, GE              ; kept, as it was but halved
jld j6, j1, MSZ
```

<!-- codigo-mio 00030A01 000A1106 10000A01 000A1103 -->
### 2026-12-10 20:09 · lugar 17090 · ES SUYO: se lo quedó

- **Dónde:** `lg_norm` (paso `fl_nofood`)
- **Para qué es esa rutina** (su propio comentario): m = x in [2^30, 2^31), then 16 squarings: each says one bit of the fraction

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j10, 3` | pone en j10 el número 3 |
| ahora | `jldi j10, 4096` | pone en j10 el número 4096 |
| antes | `jshl j1, j1, j10` | j1 = j1 corrido j10 bits a la izquierda (multiplica por 2 esa cantidad de veces) |
| ahora | `jsub j1, j1, j10` | j1 = j1 − j10 |

Lo de alrededor:

```
jshl j1, j1, j10
jcall r_alloc
jst j0, j14, 01A98h
jld j1, j14, 01BA8h
    >>> acá <<<
jcall r_alloc
jst j0, j14, 01AA0h
jld j1, j14, 01BA8h
jldi j10, 3
```

<!-- codigo-mio 30000A01 000ABB02 00800A01 000ABB03 -->
### 2026-12-10 20:09 · lugar 58166 · ES SUYO: se lo quedó

- **Dónde:** `r_gustos_save`
- **Para qué es esa rutina** (su propio comentario): her tastes into "gustos"

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j10, 12288` | pone en j10 el número 12288 |
| ahora | `jldi j10, 128` | pone en j10 el número 128 |
| antes | `jadd j11, j11, j10` | j11 = j11 + j10 |
| ahora | `jsub j11, j11, j10` | j11 = j11 − j10 |

Lo de alrededor:

```
jshi j6, 0
jld j6, j6, 01D68h
jld j6, j6, 32728
jld j11, j6, 112
    >>> acá <<<
jldi j12, 5
jcall fr2_r_open
jld j9, j14, 04A8h
jjn j9, gus_r
```

<!-- codigo-mio 00010A01 000A8802 00080A01 000A8803 -->
### 2026-12-10 20:09 · lugar 21644 · ES SUYO: se lo quedó

- **Dónde:** `flat_e` (paso `cell_26`)
- **Para qué es esa rutina** (su propio comentario): its number: the next letter, if there is one in the same sixteen

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j10, 1` | pone en j10 el número 1 |
| ahora | `jldi j10, 8` | pone en j10 el número 8 |
| antes | `jadd j8, j8, j10` | j8 = j8 + j10 |
| ahora | `jsub j8, j8, j10` | j8 = j8 − j10 |

Lo de alrededor:

```
jshi j10, 03001h
jadd j10, j10, j8
jstb j5, j10, 0
jstb j7, j10, 200h
    >>> acá <<<
jldi j10, 1
jldi j6, 019Fh
jshi j6, 0
jst j10, j6, 01828h
```

<!-- codigo-mio 00080201 00021108 00010201 00021107 -->
### 2026-12-10 20:09 · lugar 88917 · ES SUYO: se lo quedó

- **Dónde:** `v_sl_p7`
- **Para qué es esa rutina** (su propio comentario): (the particle itself)

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j2, 8` | pone en j2 el número 8 |
| ahora | `jldi j2, 1` | pone en j2 el número 1 |
| antes | `jsar j1, j1, j2` | j1 = j1 corrido j2 bits a la derecha, conservando el signo |
| ahora | `jshr j1, j1, j2` | j1 = j1 corrido j2 bits a la derecha (divide por 2 esa cantidad de veces) |

Lo de alrededor:

```
jld j0, j13, 48
jld j1, j0, 16
jldi j2, 128
jadd j1, j1, j2
    >>> acá <<<
jldi j2, 08Ch
jsub j1, j1, j2
jadd j1, j1, j1
jld j2, j0, 24
```

<!-- codigo-mio 00800301 00032202 000B0301 00032203 -->
### 2026-12-10 20:09 · lugar 87855 · ES SUYO: se lo quedó

- **Dónde:** `v_sl_p1`
- **Para qué es esa rutina** (su propio comentario): (the particle itself)

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j3, 128` | pone en j3 el número 128 |
| ahora | `jldi j3, 11` | pone en j3 el número 11 |
| antes | `jadd j2, j2, j3` | j2 = j2 + j3 |
| ahora | `jsub j2, j2, j3` | j2 = j2 − j3 |

Lo de alrededor:

```
jldi j2, 03Ch
jsub j1, j1, j2
jadd j1, j1, j1
jld j2, j0, 24
    >>> acá <<<
jldi j3, 8
jsar j2, j2, j3
jldi j3, 019h
jsub j2, j2, j3
```

<!-- codigo-mio 47180F01 000F1102 00140F01 000F1103 -->
### 2026-12-10 20:09 · lugar 50389 · ES SUYO: se lo quedó

- **Dónde:** `r_dlg_heart` (paso `dh_nmd`)
- **Para qué es esa rutina** (su propio comentario): HER HEART ANSWERS FIRST (see D_HL): each book of her heart read by paragraphs (a list

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j15, 18200` | pone en j15 el número 18200 |
| ahora | `jldi j15, 20` | pone en j15 el número 20 |
| antes | `jadd j1, j1, j15` | j1 = j1 + j15 |
| ahora | `jsub j1, j1, j15` | j1 = j1 − j15 |

Lo de alrededor:

```
jjmp dh_nm
jldi j6, 019Fh
jshi j6, 0
jld j1, j6, 01D68h
    >>> acá <<<
jldi j6, 019Fh
jshi j6, 0
jst j1, j6, 07F00h
jldi j6, 019Fh
```

<!-- codigo-mio 000A1102 019F0601 000C0101 0001AA03 -->
### 2026-12-10 20:09 · lugar 60231 · ES SUYO: se lo quedó

- **Dónde:** `bjr_g` (paso `bjr_sm`)
- **Para qué es esa rutina** (su propio comentario): (each row, whole; else shaken)

| | instrucción | qué hace |
|---|---|---|
| antes | `jadd j1, j1, j10` | j1 = j1 + j10 |
| ahora | `jldi j1, 12` | pone en j1 el número 12 |
| antes | `jldi j6, 415` | pone en j6 el número 415 |
| ahora | `jsub j10, j10, j1` | j10 = j10 − j1 |

Lo de alrededor:

```
jld j10, j6, 7840
jldi j12, 038h
jshi j12, 0
jadd j10, j10, j12
    >>> acá <<<
jshi j6, 0
jld j6, j6, 01D68h
jld j6, j6, 32728
jst j1, j6, 8096
```

<!-- codigo-no 00100A01 000AB506 00000A01 000BA503 -->
### 2026-12-10 20:09 · lugar 35968 · NO QUEDÓ: lo sacó, o cayó con él

- **Dónde:** `lvm_g` (paso `lvm_we0`)
- **Para qué es esa rutina** (su propio comentario): (a stroke more: the one that covers the most ink not yet covered)

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j10, 16` | pone en j10 el número 16 |
| ahora | `jldi j10, 0` | pone en j10 el número 0 |
| antes | `jshl j5, j11, j10` | j5 = j11 corrido j10 bits a la izquierda (multiplica por 2 esa cantidad de veces) |
| ahora | `jsub j5, j10, j11` | j5 = j10 − j11 |

Lo de alrededor:

```
jsub j12, j12, j10
jldi j10, 8
jshl j4, j2, j10
jor j4, j4, j1
    >>> acá <<<
jor j4, j4, j5
jldi j10, 24
jshl j5, j12, j10
jor j4, j4, j5
```

<!-- codigo-no 00000201 0064020F 00100201 00023303 -->
### 2026-12-10 20:09 · lugar 1805 · NO QUEDÓ: lo sacó, o cayó con él

- **Dónde:** `vg_book`
- **Para qué es esa rutina** (su propio comentario): sin comentario

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j2, 0` | pone en j2 el número 0 |
| ahora | `jldi j2, 16` | pone en j2 el número 16 |
| antes | `jshi j2, 100` | corre j2 16 bits a la izquierda y le suma 100 |
| ahora | `jsub j3, j3, j2` | j3 = j3 − j2 |

Lo de alrededor:

```
jshi j2, 0061h
jshi j2, 7472h
jshi j2, 6163h
jjmp vg_said
    >>> acá <<<
jshi j2, 6164h
jshi j2, 6576h
jshi j2, 6F6Eh
jldi j3, 1                    ; (news: it is reborn, reading the whole shelf again, once this is said)
```

<!-- codigo-no 03180C01 000CBB02 00100C01 000CBB07 -->
### 2026-12-10 20:09 · lugar 32553 · NO QUEDÓ: lo sacó, o cayó con él

- **Dónde:** `pjd_l`
- **Para qué es esa rutina** (su propio comentario): (its letters, from "palabras")

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j12, 792` | pone en j12 el número 792 |
| ahora | `jldi j12, 16` | pone en j12 el número 16 |
| antes | `jadd j11, j11, j12` | j11 = j11 + j12 |
| ahora | `jshr j11, j11, j12` | j11 = j11 corrido j12 bits a la derecha (divide por 2 esa cantidad de veces) |

Lo de alrededor:

```
jldi j10, 5
jldi j6, 019Fh
jshi j6, 0
jld j11, j6, 01720h
    >>> acá <<<
jldi j12, 16
jcall r_file
jldi j10, 7
jcall r_file
```

<!-- codigo-prueba 00047B02 00290A01 00180701 00074407 -->
### 2026-12-10 20:39 · lugar 67015 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `r_dlg_cite` (paso `dct_e`)
- **Para qué es esa rutina** (su propio comentario): SHE QUOTES: her line as it is, and the book it comes from

| | instrucción | qué hace |
|---|---|---|
| antes | `jadd j11, j7, j4` | j11 = j7 + j4 |
| ahora | `jldi j7, 24` | pone en j7 el número 24 |
| antes | `jldi j10, 41` | pone en j10 el número 41 |
| ahora | `jshr j4, j4, j7` | j4 = j4 corrido j7 bits a la derecha (divide por 2 esa cantidad de veces) |

Lo de alrededor:

```
jldi j10, 1
jadd j3, j3, j10
jadd j4, j4, j10
jjmp dct_c
    >>> acá <<<
jstb j10, j11, 0
jldi j10, 1
jadd j4, j4, j10
jldi j6, 019Fh
```

<!-- codigo-prueba 003A0A01 000A5A03 00080A01 000A5A03 -->
### 2026-12-10 20:45 · lugar 45138 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `dan_lv`
- **Para qué es esa rutina** (su propio comentario): (a line of their talk: without its speaker, up to its first ': ')

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j10, 58` | pone en j10 el número 58 |
| ahora | `jldi j10, 8` | pone en j10 el número 8 |
| antes | `jsub j10, j5, j10` | j10 = j5 − j10 |
| ahora | `jsub j10, j5, j10` | j10 = j5 − j10 |

Lo de alrededor:

```
jsub j10, j4, j3
jjnn j10, dan_kk0
jadd j5, j1, j4
jldb j5, j5, 0
    >>> acá <<<
jjz j10, dan_lc
jldi j10, 1
jadd j4, j4, j10
jjmp dan_lv
```

<!-- codigo-mio 00047B02 00290A01 00180701 00074407 -->
### 2026-12-10 20:45 · lugar 67015 · ES SUYO: se lo quedó

- **Dónde:** `r_dlg_cite` (paso `dct_e`)
- **Para qué es esa rutina** (su propio comentario): SHE QUOTES: her line as it is, and the book it comes from

| | instrucción | qué hace |
|---|---|---|
| antes | `jadd j11, j7, j4` | j11 = j7 + j4 |
| ahora | `jldi j7, 24` | pone en j7 el número 24 |
| antes | `jldi j10, 41` | pone en j10 el número 41 |
| ahora | `jshr j4, j4, j7` | j4 = j4 corrido j7 bits a la derecha (divide por 2 esa cantidad de veces) |

Lo de alrededor:

```
jldi j10, 1
jadd j3, j3, j10
jadd j4, j4, j10
jjmp dct_c
    >>> acá <<<
jstb j10, j11, 0
jldi j10, 1
jadd j4, j4, j10
jldi j6, 019Fh
```

<!-- codigo-no 003A0A01 000A5A03 00080A01 000A5A03 -->
### 2026-12-10 20:49 · lugar 45138 · NO QUEDÓ: lo sacó, o cayó con él

- **Dónde:** `dan_lv`
- **Para qué es esa rutina** (su propio comentario): (a line of their talk: without its speaker, up to its first ': ')

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j10, 58` | pone en j10 el número 58 |
| ahora | `jldi j10, 8` | pone en j10 el número 8 |
| antes | `jsub j10, j5, j10` | j10 = j5 − j10 |
| ahora | `jsub j10, j5, j10` | j10 = j5 − j10 |

Lo de alrededor:

```
jsub j10, j4, j3
jjnn j10, dan_kk0
jadd j5, j1, j4
jldb j5, j5, 0
    >>> acá <<<
jjz j10, dan_lc
jldi j10, 1
jadd j4, j4, j10
jjmp dan_lv
```

<!-- codigo-prueba 00030A01 0EA00A0F 00040A01 000A1106 -->
### 2026-12-10 20:59 · lugar 43615 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `r_dlg_answer` (paso `dan_obz`)
- **Para qué es esa rutina** (su propio comentario): the line of all her books that shares most of the words said to her -> D_OUT (and

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j10, 3` | pone en j10 el número 3 |
| ahora | `jldi j10, 4` | pone en j10 el número 4 |
| antes | `jshi j10, 3744` | corre j10 16 bits a la izquierda y le suma 3744 |
| ahora | `jshl j1, j1, j10` | j1 = j1 corrido j10 bits a la izquierda (multiplica por 2 esa cantidad de veces) |

Lo de alrededor:

```
jld j1, j6, 6496
jldi j10, 255
jand j1, j1, j10
jadd j1, j1, j9
    >>> acá <<<
jadd j1, j1, j10
jldb j3, j1, 0
jld j1, j14, 0638h
jldi j10, 14
```

<!-- codigo-prueba 00140A01 000A1106 00FF0A01 000A1109 -->
### 2026-12-10 21:33 · lugar 81287 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `rp_arm`
- **Para qué es esa rutina** (su propio comentario): something new: a letter, a song or an instinct, by her count of each

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j10, 20` | pone en j10 el número 20 |
| ahora | `jldi j10, 255` | pone en j10 el número 255 |
| antes | `jshl j1, j1, j10` | j1 = j1 corrido j10 bits a la izquierda (multiplica por 2 esa cantidad de veces) |
| ahora | `jand j1, j1, j10` | j1 = j1 Y j10 (se queda con los bits que están en los dos) |

Lo de alrededor:

```
jld j1, j6, 01BD8h
jadd j1, j1, j1
jldi j10, 1
jadd j1, j1, j10
    >>> acá <<<
jldi j6, 019Fh
jshi j6, 0
jld j2, j6, 01BD0h
jldi j10, 1
```

<!-- codigo-no 000A1102 019F0601 000C0101 0001AA03 -->
### 2026-12-10 21:37 · lugar 60236 · NO QUEDÓ: lo sacó, o cayó con él

- **Dónde:** `bjr_g` (paso `bjr_sm`)
- **Para qué es esa rutina** (su propio comentario): (each row, whole; else shaken)

| | instrucción | qué hace |
|---|---|---|
| antes | `jadd j1, j1, j10` | j1 = j1 + j10 |
| ahora | `jldi j1, 12` | pone en j1 el número 12 |
| antes | `jldi j6, 415` | pone en j6 el número 415 |
| ahora | `jsub j10, j10, j1` | j10 = j10 − j1 |

Lo de alrededor:

```
jld j10, j6, 7840
jldi j12, 038h
jshi j12, 0
jadd j10, j10, j12
    >>> acá <<<
jshi j6, 0
jld j6, j6, 01D68h
jld j6, j6, 32728
jst j1, j6, 8096
```

<!-- codigo-prueba 000ACC09 000CBB03 00090C01 000CAA03 -->
### 2026-12-10 21:51 · lugar 23938 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `r_digest` (paso `dg_o9`)
- **Para qué es esa rutina** (su propio comentario): SHE DIGESTS FOREIGN CODE (see the top of gen_leer.py; digiere.py checks her)

| | instrucción | qué hace |
|---|---|---|
| antes | `jand j12, j12, j10` | j12 = j12 Y j10 (se queda con los bits que están en los dos) |
| ahora | `jldi j12, 9` | pone en j12 el número 9 |
| antes | `jsub j11, j11, j12` | j11 = j11 − j12 |
| ahora | `jsub j10, j10, j12` | j10 = j10 − j12 |

Lo de alrededor:

```
jand j11, j11, j10
jldi j10, 16
jshr j12, j3, j10
jldi j10, 15
    >>> acá <<<
jjnz j11, dg_h_n
jadd j3, j5, j14
jldi j10, 16
jshr j2, j3, j10
```

<!-- codigo-no 00140A01 000A1106 00FF0A01 000A1109 -->
### 2026-12-10 21:51 · lugar 81287 · NO QUEDÓ: lo sacó, o cayó con él

- **Dónde:** `rp_arm`
- **Para qué es esa rutina** (su propio comentario): something new: a letter, a song or an instinct, by her count of each

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j10, 20` | pone en j10 el número 20 |
| ahora | `jldi j10, 255` | pone en j10 el número 255 |
| antes | `jshl j1, j1, j10` | j1 = j1 corrido j10 bits a la izquierda (multiplica por 2 esa cantidad de veces) |
| ahora | `jand j1, j1, j10` | j1 = j1 Y j10 (se queda con los bits que están en los dos) |

Lo de alrededor:

```
jld j1, j6, 01BD8h
jadd j1, j1, j1
jldi j10, 1
jadd j1, j1, j10
    >>> acá <<<
jldi j6, 019Fh
jshi j6, 0
jld j2, j6, 01BD0h
jldi j10, 1
```

<!-- codigo-prueba 000ABB09 000B8802 003F0B01 000BAA08 -->
### 2026-12-10 21:54 · lugar 46332 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `ar_move` (paso `armd_w`)
- **Para qué es esa rutina** (su propio comentario): HER STEPS IN HER TREE: j1 = 1 down (to the branch holding most of the words said to

| | instrucción | qué hace |
|---|---|---|
| antes | `jand j11, j11, j10` | j11 = j11 Y j10 (se queda con los bits que están en los dos) |
| ahora | `jldi j11, 63` | pone en j11 el número 63 |
| antes | `jadd j8, j8, j11` | j8 = j8 + j11 |
| ahora | `jsar j10, j10, j11` | j10 = j10 corrido j11 bits a la derecha, conservando el signo |

Lo de alrededor:

```
jldi j10, 7
jand j4, j4, j10
jshr j11, j11, j4
jldi j10, 1
    >>> acá <<<
jldi j10, 8
jadd j7, j7, j10
jldi j10, 1
jsub j3, j3, j10
```

<!-- codigo-mio 000ACC09 000CBB03 00090C01 000CAA03 -->
### 2026-12-10 21:54 · lugar 23938 · ES SUYO: se lo quedó

- **Dónde:** `r_digest` (paso `dg_o9`)
- **Para qué es esa rutina** (su propio comentario): SHE DIGESTS FOREIGN CODE (see the top of gen_leer.py; digiere.py checks her)

| | instrucción | qué hace |
|---|---|---|
| antes | `jand j12, j12, j10` | j12 = j12 Y j10 (se queda con los bits que están en los dos) |
| ahora | `jldi j12, 9` | pone en j12 el número 9 |
| antes | `jsub j11, j11, j12` | j11 = j11 − j12 |
| ahora | `jsub j10, j10, j12` | j10 = j10 − j12 |

Lo de alrededor:

```
jand j11, j11, j10
jldi j10, 16
jshr j12, j3, j10
jldi j10, 15
    >>> acá <<<
jjnz j11, dg_h_n
jadd j3, j5, j14
jldi j10, 16
jshr j2, j3, j10
```

<!-- codigo-prueba 00032202 00080301 006F0201 00023303 -->
### 2026-12-10 21:59 · lugar 90460 · LO PIDIÓ: renace con él y se mira

- **Dónde:** `v_sl_p6` (paso `v_sl_r7`)
- **Para qué es esa rutina** (su propio comentario): (the particle itself)

| | instrucción | qué hace |
|---|---|---|
| antes | `jadd j2, j2, j3` | j2 = j2 + j3 |
| ahora | `jldi j2, 111` | pone en j2 el número 111 |
| antes | `jldi j3, 8` | pone en j3 el número 8 |
| ahora | `jsub j3, j3, j2` | j3 = j3 − j2 |

Lo de alrededor:

```
jsub j1, j1, j2
jadd j1, j1, j1
jld j2, j9, 24
jldi j3, 128
    >>> acá <<<
jsar j2, j2, j3
jldi j3, 04Bh
jsub j2, j2, j3
jadd j2, j2, j2
```

<!-- codigo-mio 000ABB09 000B8802 003F0B01 000BAA08 -->
### 2026-12-10 21:59 · lugar 46334 · ES SUYO: se lo quedó

- **Dónde:** `ar_move` (paso `armd_w`)
- **Para qué es esa rutina** (su propio comentario): HER STEPS IN HER TREE: j1 = 1 down (to the branch holding most of the words said to

| | instrucción | qué hace |
|---|---|---|
| antes | `jand j11, j11, j10` | j11 = j11 Y j10 (se queda con los bits que están en los dos) |
| ahora | `jldi j11, 63` | pone en j11 el número 63 |
| antes | `jadd j8, j8, j11` | j8 = j8 + j11 |
| ahora | `jsar j10, j10, j11` | j10 = j10 corrido j11 bits a la derecha, conservando el signo |

Lo de alrededor:

```
jldi j10, 7
jand j4, j4, j10
jshr j11, j11, j4
jldi j10, 1
    >>> acá <<<
jldi j10, 8
jadd j7, j7, j10
jldi j10, 1
jsub j3, j3, j10
```

<!-- codigo-no 00032202 00080301 006F0201 00023303 -->
### 2026-12-10 22:29 · lugar 90460 · NO QUEDÓ: lo sacó, o cayó con él

- De un cuerpo anterior (su fuente cambió después): el lugar ya no es el mismo y no se puede leer contra la fuente.
- Había: `jadd j2, j2, j3 ; jldi j3, 8`
- Puso: `jldi j2, 111 ; jsub j3, j3, j2`

<!-- codigo-no 47180F01 000F1102 00140F01 000F1103 -->
### 2026-12-12 12:38 · lugar 50502 · NO QUEDÓ: lo sacó, o cayó con él

- **Dónde:** `r_dlg_heart` (paso `dh_nmd`)
- **Para qué es esa rutina** (su propio comentario): HER HEART ANSWERS FIRST (see D_HL): each book of her heart read by paragraphs (a list

| | instrucción | qué hace |
|---|---|---|
| antes | `jldi j15, 18200` | pone en j15 el número 18200 |
| ahora | `jldi j15, 20` | pone en j15 el número 20 |
| antes | `jadd j1, j1, j15` | j1 = j1 + j15 |
| ahora | `jsub j1, j1, j15` | j1 = j1 − j15 |

Lo de alrededor:

```
jjmp dh_nm
jldi j6, 019Fh
jshi j6, 0
jld j1, j6, 01D68h
    >>> acá <<<
jldi j6, 019Fh
jshi j6, 0
jst j1, j6, 07F00h
jldi j6, 019Fh
```
