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
