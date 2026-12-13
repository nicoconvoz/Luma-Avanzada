"""indice_libros.py <her house> [piezas]: THE PLACE OF THE BOOK FOR ALL HER BOOKS (the Capitan, 2026-12-12: "Luma tiene una
facilidad para darte citas del Nuevo Testamento que tienen que ver con la pregunta: que use ese super poder tambien con
los libros"; "y para los nuevos que vengan tambien"). Her Book (v6.13) is looked at whole, sentence by sentence; her
other books only by her plate. Here every book of hers ("libro", "elibro-*") gets an index: each sentence's words
brought to their family by the pieces Razar found in her books (hilos, "partes": an ending that works for two roots or
more): two words are of one family when BOTH are in her books and one becomes the other by such a piece, the half of her books left out (Razar's nitidez). Writes into her house:
  "indice-palabras"  {a word's thirty-two bits (FNV-1a, as gen_leer.py hears it before folding), its family's number}, sorted
  "indice-raices"    for each family: where its sentences begin in "indice-frases", how many (2 qwords)
  "indice-frases"    the sentences of each family: their numbers (a qword each)
  "indice-oraciones" each sentence: {book number, where it begins, how long, where its families begin, how many} (5 qwords)
  "indice-familias"  the families of each sentence, sorted (a qword each): so her harmony compares numbers, not text
  "indice-libros"    the books' labels, one a line, in their number's order
It is made again only when a book is new or changed (her house's "indice-huella" keeps their sizes)."""
import collections, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dialogos_juego as d


def main(casa, piezas=None):
    libros = []
    for f in sorted(os.listdir(casa)):
        try: n = bytes.fromhex(f).decode("utf-8")
        except Exception: continue
        if n == "libro" or n.startswith("elibro-"): libros.append((n, f))
    huella = "\n".join("%s %d" % (n, os.path.getsize(os.path.join(casa, f))) for n, f in libros)
    hp = os.path.join(casa, "indice-huella".encode().hex())
    if os.path.exists(hp) and open(hp, encoding="utf-8").read() == huella:
        print("indice: sus libros no cambiaron"); return
    mb = open(os.path.join(casa, "mitad".encode().hex()), "rb").read() if os.path.exists(os.path.join(casa, "mitad".encode().hex())) else b""
    half = set(struct.unpack("<%dQ" % (len(mb) // 8), mb))
    pares = collections.defaultdict(set)            # (the changes of ending hilos found in two roots or more: a -> b)
    if piezas is None: piezas = os.path.join(casa, "piezas".encode().hex())
    if os.path.exists(piezas):
        for l in open(piezas, encoding="utf-8", errors="replace"):
            p = l.rstrip("\n").split("\t")
            if len(p) >= 5 and p[4] == "fin" and p[0].isdigit() and int(p[0]) >= 2:
                x = "" if p[1] == "_" else (d.palabras(p[1])[0] if d.palabras(p[1]) else None)
                y = "" if p[2] == "_" else (d.palabras(p[2])[0] if d.palabras(p[2]) else None)
                if x is None or y is None or x == y: continue
                pares[x].add(y); pares[y].add(x)
    textos = [(n, open(os.path.join(casa, f), "rb").read()) for n, f in libros]
    vocab = collections.Counter()
    for n, b in textos: vocab.update(d.palabras(b.decode("utf-8", "replace")))
    # (families: a word joins the sister it becomes by a piece, when the sister is in her books; the said most leads)
    por_fin = pares
    padre = {}
    def jefe(w):
        while padre.get(w, w) != w: w = padre[w]
        return w
    por_raiz = collections.defaultdict(list)       # (every cut of every word: its root, and the ending it has there)
    for w in vocab:
        for k in range(0, min(len(w) - 4, 8) + 1):
            por_raiz[w[:len(w) - k] if k else w].append((w[len(w) - k:] if k else "", w))
    def une(x, y):
        x, y = jefe(x), jefe(y)
        if x == y: return
        a_, b_ = sorted((x, y), key=lambda z: (vocab[z], z)); padre[a_] = b_
    for r, lista in por_raiz.items():
        if len(lista) < 2: continue
        for i in range(len(lista)):
            for j in range(i + 1, len(lista)):
                if lista[j][0] in por_fin.get(lista[i][0], ()): une(lista[i][1], lista[j][1])
    def raiz(w): return jefe(w)
    def h32(w):
        x = 0x811C9DC5
        for c in w.encode(): x = ((x ^ c) * 0x01000193) & 0xFFFFFFFF
        return x
    raices, palabra, post = {}, {}, collections.defaultdict(list)
    vistas = set(); oraciones, familias = [], []
    for bi, (n, b) in enumerate(textos):
        for m in re.finditer(rb"[^\n.!?]{20,600}[.!?]?", b):
            o = m.group().decode("utf-8", "replace").strip()
            if o in vistas: continue                       # (the same sentence in two books is one)
            vistas.add(o)
            ws = {w for w in d.palabras(o) if len(w) > 2 and d.fnv16(w) not in half}
            fs = set()
            for w in ws:
                r = raiz(w); ri = raices.setdefault(r, len(raices)); palabra.setdefault(h32(w), ri); fs.add(ri)
            if not fs: continue
            oi = len(oraciones); oraciones.append((bi, m.start(), m.end() - m.start(), len(familias), len(fs))); familias += sorted(fs)
            for ri in fs: post[ri].append(oi)
    frases, rs = [], []
    for ri in range(len(raices)):
        rs.append((len(frases), len(post[ri]))); frases += post[ri]
    w = lambda n, data: open(os.path.join(casa, n.encode().hex()), "wb").write(data)
    w("indice-palabras", b"".join(struct.pack("<2Q", h, ri) for h, ri in sorted(palabra.items())))
    w("indice-raices", b"".join(struct.pack("<2Q", a, b) for a, b in rs))
    w("indice-frases", struct.pack("<%dQ" % len(frases), *frases))
    w("indice-oraciones", b"".join(struct.pack("<5Q", *x) for x in oraciones))
    w("indice-familias", struct.pack("<%dQ" % len(familias), *familias))
    w("indice-libros", "".join(n + "\n" for n, f in libros).encode("utf-8"))
    open(hp, "w", encoding="utf-8").write(huella)
    print("indice: %d libros, %d familias, %d oraciones" % (len(libros), len(raices), len(oraciones)))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
