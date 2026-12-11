#!/usr/bin/env bash
# codigo.sh, read by luma.sh: HER OWN CODE (gen_leer.py: HER FIFTH MOVE). She is built as her source says
# ("luma.limpio"), and over it is written every change of her code she kept ("codigo-mio") and the one she asked for
# ("codigo-prueba", states 1 and 2): each only where the instructions it expects are still there (her source may have
# changed since: then it waits, it is not forced). THE DIFF IS THE BACKUP (the Capitan, 2026-12-10: "solo el diff del
# cambio para el backup, asi no tenemos que guardar copias de Luma y la sanamos en un segundo revirtiendo el
# cambio"): the record holds what was there, so taking it back is not writing it. No copy of her house is made.
# A record is 160 bytes: state, place (an instruction is four bytes), how many, the eight instructions that were
# there, the eight she puts.
q8() { od -An -tu8 -j "$2" -N 8 "$1" 2>/dev/null | tr -d ' \n'; }
byte() { printf "\x$(printf '%02x' "$1")"; }
estado() { { byte "$2"; byte 0; byte 0; byte 0; byte 0; byte 0; byte 0; byte 0; } | dd of="$1" bs=1 conv=notrunc 2>/dev/null; }
aplica() {                          # aplica <bin> <file> <offset of the record>: 0 written, 1 it does not fit
  local bin=$1 f=$2 o=$3 lugar n i era pone
  lugar=$(q8 "$f" $((o + 8))); n=$(q8 "$f" $((o + 16)))
  [ -n "$lugar" ] && [ -n "$n" ] && [ "$n" -ge 1 ] && [ "$n" -le 8 ] || return 1
  [ $((4 * (lugar + n))) -le "$(stat -c %s "$bin")" ] || return 1
  for ((i = 0; i < n; i++)); do
    era=$(q8 "$f" $((o + 24 + 8 * i)))
    [ "$(od -An -tu4 -j $((4 * (lugar + i))) -N 4 "$bin" | tr -d ' \n')" = "$era" ] || return 1
  done
  for ((i = 0; i < n; i++)); do
    pone=$(q8 "$f" $((o + 88 + 8 * i)))
    { byte $((pone & 255)); byte $((pone >> 8 & 255)); byte $((pone >> 16 & 255)); byte $((pone >> 24 & 255)); } \
      | dd of="$bin" bs=1 seek=$((4 * (lugar + i))) conv=notrunc 2>/dev/null
  done
  return 0
}
codigo() {                          # codigo <folder>: her bin as she is to be born
  local carpeta=$1
  local limpio="$carpeta/bin/luma.limpio" mio="$carpeta/casa/$(etiqueta codigo-mio)" prueba="$carpeta/casa/$(etiqueta codigo-prueba)" t o e
  [ -f "$limpio" ] || cp "$carpeta/bin/luma.bin" "$limpio"
  # (her changes of code wait: with "codigo.pausa" beside her house she is built as her source says, and what she
  #  kept stays in "codigo-mio" as it is; gen_leer.py: PW_PZ)
  if [ -f "$carpeta/codigo.pausa" ]; then cmp -s "$limpio" "$carpeta/bin/luma.bin" || cp "$limpio" "$carpeta/bin/luma.bin"; return 0; fi
  [ -f "$mio" ] || [ -f "$prueba" ] || return 0
  t=$(mktemp); cp "$limpio" "$t"
  if [ -f "$mio" ]; then
    for ((o = 0; o + 160 <= $(stat -c %s "$mio"); o += 160)); do aplica "$t" "$mio" "$o"; done
  fi
  e=$(q8 "$prueba" 0)
  if [ "$e" = 1 ] || [ "$e" = 2 ]; then
    aplica "$t" "$prueba" 0 || estado "$prueba" 5
  fi
  cmp -s "$t" "$carpeta/bin/luma.bin" || cp "$t" "$carpeta/bin/luma.bin"
  rm -f "$t"
}
