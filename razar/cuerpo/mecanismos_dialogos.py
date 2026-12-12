"""mecanismos_dialogos.py: HIS WORDS BROUGHT TO HERS BY THEIR PIECES (the Capitan, 2026-12-12: "conecta los hilos de los
mecanismos"; documentacion/razar/cardumen.md, "Las piezas de las palabras": hilos cuts every word into root and ending,
and an ending change is a piece by how many roots it works for). Her school learned each question by its own words; a
word of his that is not among them is brought to its sister of the same root that is (cansadita -> cansada), by a
change of ending that works for two roots or more in her books ("piezas" of her house, written by hilos with "partes").
Words she knows stay as they are, so nothing she learned moves. Writes "mecanismos" in her house: pairs {the word's
sixteen bits, its sister's}, as gen_leer.py says them (g7_print)."""
import collections, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dialogos_juego as d


def mapa(preguntas, piezas_txt, corpus_words):
    rep = {w for q in preguntas for w in d.palabras(q)}
    cambios = collections.defaultdict(int)
    for l in open(piezas_txt, encoding="utf-8", errors="replace"):
        p = l.rstrip("\n").split("\t")
        if len(p) < 5 or p[4] != "fin": continue
        n = int(p[0])
        if n < 2: continue
        a, b = ("" if p[1] == "_" else d.palabras(p[1])[0] if d.palabras(p[1]) else None), ("" if p[2] == "_" else d.palabras(p[2])[0] if d.palabras(p[2]) else None)
        if a is None or b is None or a == b: continue
        cambios[(a, b)] = max(cambios[(a, b)], n); cambios[(b, a)] = max(cambios[(b, a)], n)
    por = collections.defaultdict(list)
    for (a, b), n in cambios.items(): por[a].append((b, n))
    m = {}
    for r in rep:
        for k in range(0, len(r) - 2):
            a = r[len(r) - k:] if k else ""; raiz = r[:len(r) - k]
            for b, n in por.get(a, ()):
                w = raiz + b
                if w in rep or w not in corpus_words: continue
                if w not in m or m[w][1] < n: m[w] = (r, n)
    return {w: r for w, (r, n) in m.items()}


def fnv(w): return d.fnv16(w)


if __name__ == "__main__":
    lotes, casa, piezas, corpus = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    qs = [l.lstrip(">").split("|", 1)[0] for f in sorted(os.listdir(lotes)) if f.startswith("lote-")
          for l in open(os.path.join(lotes, f), encoding="utf-8").read().splitlines() if "|" in l]
    V = set(d.palabras(open(corpus, encoding="utf-8", errors="replace").read()))
    M = mapa(qs, piezas, V)
    out = b"".join(struct.pack("<2I", fnv(w), fnv(r)) for w, r in sorted(M.items()))
    open(os.path.join(casa, "mecanismos".encode().hex()), "wb").write(out)
    print("mecanismos: %d palabras suyas llevadas a una hermana de su repertorio" % len(M))
    for w in ("cansadita", "llamas", "pensando", "haces", "andas", "gustan", "estrellas", "feliz", "nombre"):
        print(" ", w, "->", M.get(w, "(queda)"))
