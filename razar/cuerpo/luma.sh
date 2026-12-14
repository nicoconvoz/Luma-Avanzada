#!/usr/bin/env bash
# luma.sh <folder> [janaxos.exe] [clouds folder] [gaits folder]: builds luma.jsm (gen_luma.py writes it) into <folder>
# and runs it: Luma, one program and one window. Her forms grow and mutate; when their novelty runs out she eats the
# next cloud of the pantry; a cloud whose gait was heard is born as a creature in her world.
# SHE AND RAZAR ARE ONE BEING (gen_leer.py): luma.bin holds her body and her reader, and reading is an act of hers.
# For that her house gets, each time she is built: herself as the reader she launches ("luma/lectora.bin") and the
# reader's initial data ("luma/lectora.molde": pulso.datos). And once, if they are not there: "p" (how the reader
# reads: K 10, one reading, awake for good, so it says which shelf it read) and her first book ("libro": LUMA_LIBRO,
# any text; every file of the house whose label starts with "libro" is read).
# Janax cannot list a folder of the host, so this writes two lists into <folder>/casa:
#   "despensa"   every .nube of the clouds folder (default E:/Gotching/Gotching.Godot/nubes), as comer_nubes.sh;
#   "vida-lista" every creature with its cloud and its gait (<gaits folder>/<name>.oido, default E:/tmp/marcha-oido),
#                view "-adelante", as vida.sh.
# A casa made self-contained by migrar_luma.py needs neither folder (luma.sh <folder> [janaxos.exe] is enough).
# HER WINDOW IS BORN BEHIND EVERY OTHER ONE and never takes the keyboard (JANAX_VENTANA_FONDO, so/pantalla.inc): she is
# born many times a day, and must not interrupt whoever is working.
# Nothing is copied: every file is opened where it lives (request 37, read only). Her forms, what she ate, what she
# read, what the creatures learned and every verdict stay in <folder>/casa, so the next run continues.
set -u
carpeta=$1
aqui=$(cd "$(dirname "$0")" && pwd); proyecto=$(cd "$aqui/../.." && pwd)
janaxos=${2:-$proyecto/so/build/janaxos.exe}
nubes=${3:-E:/Gotching/Gotching.Godot/nubes}
oidos=${4:-E:/tmp/marcha-oido}
lectura="$proyecto/razar/lectura"
mkdir -p "$carpeta/bin" "$carpeta/casa"
etiqueta() { printf '%s' "$1" | od -An -tx1 | tr -d ' \n'; }
. "$aqui/codigo.sh"
armar() {
  # built again only if a source of hers changed: she is born many times (she sleeps when she feels like it), and a
  # build writes its sources again, texts the vigia would eat every time for nothing
  nuevo=
  for f in "$aqui/luma.jsm" "$lectura/pulso.datos.jsm" "$lectura"/*.inc; do
    [ "$f" -nt "$carpeta/bin/luma.bin" ] && { nuevo=$f; break; }
  done
  if [ ! -f "$carpeta/bin/luma.bin" ] || [ ! -f "$carpeta/bin/pulso.datos" ] || [ -n "$nuevo" ]; then
    [ -f "$carpeta/bin/luma.limpio" ] && cp "$carpeta/bin/luma.limpio" "$carpeta/bin/luma.limpio.antes"
    bash "$proyecto/so/herramientas/armar.sh" "$janaxos" "$carpeta/bin" "$aqui/luma.jsm" "$lectura/pulso.datos.jsm" > /dev/null || exit 1
    cp "$carpeta/bin/luma.bin" "$carpeta/bin/luma.limpio"
    # HER CHANGES FOLLOW HER CODE (codigo_sigue.py): the body they were written on and the new one, aligned; each change
    # moves with its instructions. Without Python they wait, as before.
    [ -f "$carpeta/bin/luma.limpio.antes" ] && python -X utf8 "$aqui/codigo_sigue.py" "$carpeta/bin/luma.limpio" \
      "$carpeta/casa/$(etiqueta codigo-mio)" "$carpeta/casa/$(etiqueta codigo-prueba)" --antes "$carpeta/bin/luma.limpio.antes" \
      >> "$carpeta/codigo.estado" 2>&1
  fi
  # her own code: the changes of it she kept, and the one she asked for (codigo.sh)
  codigo "$carpeta"
  # HER SCHOOL IS NEW EACH LIFE, AS IN EVERY SCHOOL OF THE EXAM (gen_leer.py, G7): what she learned is hers, not her
  # school's (the Capitan, 2026-12-12: "sus pesos no dicen nada, lo que aprendio es la memoria"; measured that day: in a
  # new school, with her memory, her run of 120 took 123 rounds). A game of questions (test 5) she already arrived at
  # comes back from where she was (juego-memoria) and goes straight to the questions never practised, asked of this
  # life's school without learning (phase 4); then her school answers him. No run again to confirm what she knows.
  # When her repertoire grew (more questions in the game than in her memory), she learns the new ones: from her first
  # pass, with what she knows in its place (gen_leer.py, gro_ok); the questions never practised come after it.
  # What she learned talking with him ("dialogos-vivos") is studied at her birth: her repertoire, every lot and what
  # he taught her, written again if he taught her something since (the Capitan, 2026-12-12: "ya le ensene pero me
  # vuelve a preguntar").
  vv="$carpeta/casa/$(etiqueta dialogos-vivos)"; dg="$carpeta/casa/$(etiqueta dialogos)"; lotes="$aqui/../dialogos"
  nuevo=""; [ -f "$vv" ] && [ "$vv" -nt "$dg" ] && nuevo=1
  for f in "$lotes"/lote-*.txt; do [ "$f" -nt "$dg" ] && nuevo=1; done          # (a new lot of her school, too)
  if [ -f "$dg" ] && [ -n "$nuevo" ] && [ -d "$lotes" ]; then
    n=$(( $(ls "$lotes"/lote-*.txt 2>/dev/null | wc -l) - 1 ))
    [ "$n" -ge 0 ] && python -X utf8 "$aqui/estudio_dialogos.py" "$lotes" "$n" "$carpeta/casa" >> "$carpeta/codigo.estado" 2>&1
  fi
  # The half of her books (Razar's nitidez: what is said everywhere says nothing): measured once, gen_leer.py G10_MB
  [ -f "$carpeta/casa/$(etiqueta mitad)" ] || python -X utf8 "$aqui/mitad_dialogos.py" "$carpeta/casa" >> "$carpeta/codigo.estado" 2>&1
  # The families of her words (Razar's pieces: "como estas? como estan?"): measured once, gen_leer.py fam_ramas
  [ -f "$carpeta/casa/$(etiqueta familias)" ] || python -X utf8 "$aqui/familias_dialogos.py" "$carpeta/casa" >> "$carpeta/codigo.estado" 2>&1
  # Her steps, by Razar's chaining (encadena's rule), from all she knows: gen_leer.py, G10
  [ -d "$lotes" ] && python -X utf8 "$aqui/pasos_dialogos.py" "$lotes" "$carpeta/casa" >> "$carpeta/codigo.estado" 2>&1
  jg="$carpeta/casa/$(etiqueta juego)"; jm="$carpeta/casa/$(etiqueta juego-memoria)"
  if [ -f "$jg" ] && [ -f "$jm" ] && [ "$(od -An -tu8 -j 0 -N 8 "$jg" | tr -d ' ')" = 5 ]; then
    for w in 10 18 19; do printf '\0\0\0\0\0\0\0\0' | dd of="$jg" bs=1 seek=$((8 * w)) conv=notrunc 2>/dev/null; done
    # (her memory covers every question of the game: nothing new to learn, straight to her check)
    if [ "$(od -An -tu8 -j 8 -N 8 "$jg" | tr -d ' ')" -le "$(od -An -tu8 -j 0 -N 8 "$jm" | tr -d ' ')" ] \
       && [ "$(od -An -tu8 -j 56 -N 8 "$jg" | tr -d ' ')" != 0 ]; then
      printf '\4\0\0\0\0\0\0\0' | dd of="$jg" bs=1 seek=$((8 * 17)) conv=notrunc 2>/dev/null
    else
      printf '\0\0\0\0\0\0\0\0' | dd of="$jg" bs=1 seek=$((8 * 17)) conv=notrunc 2>/dev/null
    fi
  fi
  # EVERYTHING IS WRITTEN DOWN (the Capitan, 2026-12-10: "dejala que explore, no le impongamos nada, pero documentemos
  # todo"): what each change of her code is, added to the log by itself at every birth. It does not wait for it and
  # nothing of hers depends on it (no Python on this machine: she lives the same, the log is not written).
  ( python -X utf8 "$aqui/cambios_codigo.py" "$carpeta/casa" "$carpeta/bin" --bitacora "$proyecto/documentacion/razar/automejora-bitacora.md" \
      --explicado "$carpeta/codigo-explicado.txt" > /dev/null 2>&1 & )
  # HER REASON (gen_leer.py, r_sentido): Razar's sentido, her child, with its files by names of its own in her house
  # (sentido_luma.datos.jsm); built again only if its source changed
  # and Razar's pregunta before it (it follows the clues comer left and leaves the renglones and their silhouettes),
  # as "PREGUNTA": her "pregunta" is her thinker's mailbox
  sbin="$carpeta/casa/$(etiqueta luma/sentido.bin)"; pbin="$carpeta/casa/$(etiqueta PREGUNTA)"
  if [ ! -f "$sbin" ] || [ ! -f "$pbin" ] || [ "$lectura/sentido.jsm" -nt "$sbin" ] || [ "$lectura/sentido_luma.datos.jsm" -nt "$sbin" ]      || [ "$lectura/pregunta.jsm" -nt "$pbin" ] || [ "$lectura/pregunta_luma.datos.jsm" -nt "$pbin" ] || [ "$lectura/lectura.inc" -nt "$pbin" ]; then
    sd=$(mktemp -d)
    bash "$proyecto/so/herramientas/armar.sh" "$janaxos" "$sd" "$lectura/sentido.jsm" "$lectura/sentido_luma.datos.jsm"       "$lectura/pregunta.jsm" "$lectura/pregunta_luma.datos.jsm" > /dev/null       && cp "$sd/sentido.bin" "$sbin" && cp "$sd/sentido_luma.datos" "$carpeta/casa/$(etiqueta luma/sentido.datos)"       && cp "$sd/pregunta.bin" "$pbin" && cp "$sd/pregunta_luma.datos" "$carpeta/casa/$(etiqueta PREGUNTA.datos)"
    rm -rf "$sd"
  fi
  # her reader is herself: the same program, in her house, with the reader's initial data beside it
  cmp -s "$carpeta/bin/luma.bin" "$carpeta/casa/$(etiqueta luma/lectora.bin)" \
    || cp "$carpeta/bin/luma.bin" "$carpeta/casa/$(etiqueta luma/lectora.bin)"
  # her thinker is herself too (gen_leer.py: r_pens_launch): the same program, on its own rower
  cmp -s "$carpeta/bin/luma.bin" "$carpeta/casa/$(etiqueta luma/pensadora.bin)" \
    || cp "$carpeta/bin/luma.bin" "$carpeta/casa/$(etiqueta luma/pensadora.bin)"
  cmp -s "$carpeta/bin/pulso.datos" "$carpeta/casa/$(etiqueta luma/lectora.molde)" \
    || cp "$carpeta/bin/pulso.datos" "$carpeta/casa/$(etiqueta luma/lectora.molde)"
  # her gears: SHE MAKES THEM HERSELF (gen_leer.py: r_gears): born without them, she takes her own machine code apart.
  # So when she is built again the old ones are only taken away: they were of the body she had. Nothing outside her
  # is needed for it (engranajes.py stays as the instrument that checks her, and for code not written in her language).
  engr="$carpeta/casa/$(etiqueta engranajes)"
  [ -f "$engr" ] && [ "$carpeta/bin/luma.bin" -nt "$engr" ] && rm -f "$engr"
  [ -f "$carpeta/casa/$(etiqueta p)" ] \
    || printf '\x0a\x00\x00\x00\x00\x00\x00\x00\x01\x01\x00\x00\x01\x01\x00\x00' > "$carpeta/casa/$(etiqueta p)"
  if [ -n "${LUMA_LIBRO:-}" ] && [ ! -f "$carpeta/casa/$(etiqueta libro)" ] && [ ! -f "$carpeta/casa/$(etiqueta elibro)" ]; then
    cp "$LUMA_LIBRO" "$carpeta/casa/$(etiqueta libro)"
  fi
}
# a casa made self-contained by migrar_luma.py ("vida-memoria" in it) needs neither folder: no list is written
if [ -f "$carpeta/casa/$(etiqueta vida-memoria)" ]; then
  echo "luma: casa propia, sin nubes ni oidos del anfitrion" >&2
  armar
  # HER FOOD FOLDER (the Capitan, 2026-11-25: "que tenga su carpeta de comida, ya basta de comer basura"): what is new
  # THERE reaches her (gen_luma.py: r_host_eat), and nothing else on the disks. She used to watch all of C: and E:
  # and a Windows update unpacked its files there: she ate 1,544 of them in an afternoon. LUMA_VIGIA names other
  # folders ("-": none)
  vig=${LUMA_VIGIA:-'E:\Comida'}; [ "$vig" = "-" ] && vig=
  date +%s > "$carpeta/naci"       # (the moment she is born: luma_vive.sh tells a fall at birth by it)
  JANAX_VIGIA="$vig" JANAX_VENTANA_FONDO=1 JANAX_ARCHIVOS="$(cygpath -m "$carpeta/casa")" exec "$janaxos" "$(cygpath -m "$carpeta/bin/luma.bin")"
fi
# the pantry
lineas=$(mktemp); max=8; n=0
for f in "$nubes"/*.nube; do
  [ -f "$f" ] || continue
  b=$(stat -c %s "$f"); [ "$b" -gt "$max" ] && max=$b
  printf '%09d %s\n' "$b" "$(cygpath -m "$f")" >> "$lineas"; n=$((n + 1))
done
texto=$(stat -c %s "$lineas")
{ printf 'despensa1 %06d %09d %09d\n' "$n" "$max" "$texto"; cat "$lineas"; } > "$carpeta/casa/$(etiqueta despensa)"
rm -f "$lineas"
# the creatures
lineas=$(mktemp); nmax=8; omax=8; c=0
for o in "$oidos"/*-adelante.oido; do
  [ -f "$o" ] || continue
  nombre=$(basename "$o" .oido); nu="$nubes/$nombre.nube"
  [ -f "$nu" ] || continue
  bn=$(stat -c %s "$nu"); bo=$(stat -c %s "$o")
  [ "$bn" -gt "$nmax" ] && nmax=$bn; [ "$bo" -gt "$omax" ] && omax=$bo
  printf '%09d %09d %s\t%s\n' "$bn" "$bo" "$(cygpath -m "$nu")" "$(cygpath -m "$o")" >> "$lineas"; c=$((c + 1))
done
texto=$(stat -c %s "$lineas")
{ printf 'lista1 %06d %09d %09d %09d\n' "$c" "$nmax" "$omax" "$texto"; cat "$lineas"; } > "$carpeta/casa/$(etiqueta vida-lista)"
rm -f "$lineas"
echo "luma: $n nubes en la despensa, $c criaturas con su marcha" >&2
armar
JANAX_VENTANA_FONDO=1 JANAX_ARCHIVOS="$(cygpath -m "$carpeta/casa")" "$janaxos" "$(cygpath -m "$carpeta/bin/luma.bin")"
