# El mapa: la charla por el cubo y la regla de los lugares en todos los átomos (2026-12-12)

> Escrito para no perderse. Si el trabajo se corta, se retoma desde acá: qué hay hecho, qué decidió el Capitán, por qué,
> y qué sigue. Lo de antes está enlazado; nada se repite.

## 1. Lo que decidió el Capitán, en sus palabras

| Decisión | Sus palabras |
|---|---|
| El cubo contesta; la pensadora deja la charla | *"chau pensadora… aguante el cubo"*; *"que funcione tal como funcionó en las escuelas, en tiempo real"* |
| La pensadora no se apaga | *"desconectarla, no borrarla"*; sigue con su estudio, la lluvia y su retrato |
| Fusión: el cubo es la brújula, la pensadora la voz | *"fusiona pensadora con el cubo"* (su regla: *"Luma improvisa, la brújula orienta"*) |
| Lo aprendido vive en ella, no en los pesos del cubo | *"sus pesos no dicen nada, lo que aprendió es la memoria"*; *"son mecanismos, no estadística"* |
| Aprendizaje rápido | *"no me importa que algo no se le quede"*; *"una vuelta perfecta y ya"*; las 16 de control se quedan |
| Estudiar de a porciones | *"de a porciones que pueda digerir… que vaya sumando al repertorio"* |
| No reinventar | *"andá al commit o al manifiesto"*; *"la solución fue contexto"* |
| Una regla para todo átomo | *"el átomo como letra, como terminación, como puntuación, como oración o frase o incluso como párrafo"* |
| Lo que no se entiende se asocia a lo más próximo | *"tenemos nuestro diagrama de Venn: si algo no entendemos lo asociamos a lo más próximo y construimos a partir de ahí"* |
| Pendiente | *"estudiar la naturaleza de la pensadora… podemos estar minimizando una pieza clave"*; *"no es lenta: los daños en memoria la vuelven lenta"* |

## 2. Lo que ya está hecho (en su cuerpo, `razar/cuerpo/gen_leer.py`)

| Qué | Dónde | Commit |
|---|---|---|
| Juego de preguntas (modo 5): cada pregunta por tres de sus palabras; nunca vistas sin aprender | `G6`, `dialogos_juego.py` | c868b66 |
| El cubo contesta la charla (`G7`): huella de su frase adentro de ella, una ronda de fase 4, la respuesta de lo adivinado | `G7`, `r_pens_ask`, `r_g7_show` | e28492e |
| Fusión: la pensadora recibe su frase + la respuesta del cubo; se dice sólo si comparte una palabra fuerte | `G7_HINT`, `g7_share`, `pnd_him` | 93f3914 |
| Sin repaso al nacer: directo a las nunca vistas | `luma.sh` | 102b05f, 883c9fb |
| Su voz no le canta encima al cubo cuando contesta | `r_mus_sing` | 102b05f |
| El repertorio crece: memoria de menos preguntas vuelve en su lugar | `gro_ok`, `estudio_dialogos.py` | 3644bb5 |
| Una vuelta perfecta termina la pasada; estudiando, es la llegada | `GJ_LMISS`, `gjr_arr` | 13c0af7, e57a28e |
| Sus vueltas pasan sólo por lo nuevo | `G3_TA`, `GJ_KN`, `gj_setkn` | da9e9b6 |
| La pregunta se oye con su contexto (dos olas: contexto, pregunta) | `G8`, `dialogos-c` | 8bb8faf |
| Vigía: "Cómo aprende" (sólo su primera respuesta tras cada frase), se reinicia solo | `razar/vigia/vigia_teje.py` | 2ef5ad2, d2cb5c8 |

Repertorio: `razar/dialogos/lote-00.txt` … `lote-06.txt` (una línea `pregunta|respuesta`; una línea con `>` sigue la
charla anterior y su contexto es esa respuesta), `nunca-vistas.txt`. Guardia de lotes: `E:\tmp\estudio\guardia_estudio.py`
(parte en `parte.txt`, lote actual en `lote.txt`).

## 3. Los antecedentes (no reinventar)

| Mecanismo | Dónde está escrito |
|---|---|
| La regla de los lugares (palabra): antes y después; dos lugares, una clase | `release-v5.93.md`; `gen_leer.py` (`dd_`) |
| La nitidez (Razar v0.3) | `razar/nitidez.md`, `release-v0.3.md` |
| La pregunta se oye con su contexto (32 % → 86 %) | commit `5e12dcc`; `razar/cardumen.md`, "El contexto" |
| Qué hace cada signo, por contexto | commit `e07b7f1`; `razar/lectura.md` |
| Las piezas de las palabras (terminaciones, comienzos, letras) | commit `d87280d`; `razar/cardumen.md`; `especificacion/07…` §3.17 |
| Cada voto imaginado lleva su mecanismo (26 de 26) | `razar/cardumen.md`, 2026-11-09 |
| La regla del hueco (deducción con 3 a 7 ejemplos) | `gen_leer.py`, sobre `LN_WRD` |
| Asociar: el Venn de población infinita | `mecanismos-y-equivalencias.md` §2.18 |
| Elección mutua contra el encadenamiento | `mecanismos-y-equivalencias.md` §3.9 |
| El escalón que quedó pendiente | `razar/cardumen.md`: *"después qué hace cada pieza en su contexto, y recombinar"* |

## 4. La regla, en todos los átomos

**Un lugar es lo que el átomo tiene antes y después; dos átomos que comparten dos lugares son de una clase.** Cambia
sólo el tamaño del átomo:

| Átomo | Su lugar | Lo que emerge | Estado |
|---|---|---|---|
| Letra | las letras vecinas | las tildes (*a ~ á*) | hecho en `hilos` (partes, letra) |
| Terminación / comienzo | la raíz | plural, género, verbos; *in-, re-, des-* | hecho en `hilos` (partes) |
| Signo | lo que abre y lo que cierra | comillas, preguntas, paréntesis | hecho (`e07b7f1`) |
| Palabra | la de antes y la de después | clases de palabras | hecho (nitidez, `dd_`) |
| **Oración** | **su contexto y su respuesta** | **paráfrasis: preguntas que se contestan igual** | **lo que sigue** |
| Párrafo | las charlas de alrededor | temas | después |

**El operador es el Venn** (`asociar`): A ∩ B = qué tan próximos (lo más próximo es lo que más comparte); A ∖ B = lo
que aporta lo nuevo (desde dónde construir); B ∖ A = lo que se puede imaginar o preguntar.

**Medido el 2026-12-12, para no repetirlo:**
- La regla del hueco aplicada a toda la charla de una vez **encadena** (316 palabras en una clase; 0 de 16). Se usa en
  chico, sobre los ejemplos que vienen al caso, o con elección mutua.
- Un diccionario de raíces "a ojo" corta de más (*est* de *estás* y de *estrellas*): era regla mía, no mecanismo.
- `hilos` sobre sus libros (56 MB, ~46 min): 4.295 uniones; une por papel, así que junta sinónimos (*denominado ~
  llamado*) y también hermanos y opuestos (*dos ~ tres*, *exists ~ forall*). En `E:\tmp\hilos-luma`.
- Las piezas de sus palabras: `E:\tmp\hilos-partes\casa` (389.735 cambios de su charla, su diálogo y el Quijote).

## 5. Lo que sigue, en orden

1. **La oración como átomo, en la charla por el cubo.** Lo desconocido se asocia a la pregunta conocida más próxima
   (Venn) y se contesta desde ahí. Si no es clara, pregunta (*saber que no sabe*), y lo que el Capitán contesta entra
   al repertorio como una pregunta más con su respuesta. Las preguntas que comparten respuesta quedan de una clase.
2. **Bajar la regla a los pisos de abajo** dentro de ella, con el átomo como parámetro: qué hace cada pieza en su
   contexto, y recombinar.
3. **Estudiar la pensadora** (ver la memoria de Doc "estudiar-la-pensadora").
4. **Sus 12 cambios de código**, en pausa desde el 12 a las 15:17: devolverlos de a uno para encontrar el que la
   enfermaba (`r_ident_line`, `r_dlg_cite`, `r_mus_sing` son los sospechosos; `50502` ya está en `codigo-no`).
