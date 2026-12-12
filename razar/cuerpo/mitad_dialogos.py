"""mitad_dialogos.py <her house>: THE HALF OF HER BOOKS (Razar's nitidez, documentacion/razar/nitidez.md: "lo que se dice en
todos lados no dice nada de nadie"). The words said most, that together make half of all the words of her books, as
gen_leer.py hears them (sixteen bits each, g7_print), into "mitad" of her house: they are no word in common (G10_MB)."""
import collections, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dialogos_juego as d
casa = sys.argv[1]; cnt = collections.Counter()
for f in os.listdir(casa):
    try: n = bytes.fromhex(f).decode("utf-8")
    except Exception: continue
    if n.startswith("elibro-") or n in ("charla-libros", "dialogo"):
        cnt.update(d.palabras(open(os.path.join(casa, f), "rb").read().decode("utf-8", "replace")))
tot = sum(cnt.values()); acc = 0; half = []
for w, k in cnt.most_common():
    if acc >= tot / 2: break
    acc += k; half.append(w)
open(os.path.join(casa, "mitad".encode().hex()), "wb").write(b"".join(struct.pack("<Q", d.fnv16(w)) for w in half))
print("mitad: %d palabras hacen la mitad de %d" % (len(half), tot), " ".join(half[:40]))
