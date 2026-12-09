"""mejoras.py [her house] [--deshacer]: what Luma mended in how she reads, by herself (gen_leer.py: HER PREFACE).

Reads, without touching anything: "prefacio" (her state: the word that stayed and her base), "prefacio-cuenta" (the count of every word tried),
every "mejoras/NNNNNN" (the diff of each improvement that passed) and "prefacio-no" (the words that did not pass).

--deshacer: puts back the preface there was before her LAST improvement (writes "prefacio"; the diff file stays, so
nothing is lost and it can be read again). ONLY WITH HER ASLEEP: her body keeps its preface in memory and writes it
at every count, so it would write over this."""
import os, struct, sys

LET = "0123456789:;<=>?"


def label(casa, name): return os.path.join(casa, name.encode().hex())


def letters(lo, hi):
    s = ""
    for w in (lo, hi):
        while w: s += LET[w & 15]; w >>= 4
    return s


def pct(k, n): return "%.1f %%" % (100.0 * k / n) if n else "-"


def main():
    argv = [a for a in sys.argv[1:] if not a.startswith("--")]
    casa = argv[0] if argv else "E:/Luma/casa"
    p = label(casa, "prefacio")
    if not os.path.exists(p) or os.path.getsize(p) < 120:
        print("todavia no tiene prefacio (el archivo `prefacio` no esta o esta vacio)"); st = None
    else:
        st = list(struct.unpack("<15q", open(p, "rb").read(120)))
        J, C, N0, K0 = st[:4]; ID = st[8]
        print("su prefacio: la palabra %d  `%s`   (mejoras que pasaron: %d)" % (J, letters(st[9] & (2**64-1), st[10] & (2**64-1)), ID) if J else "su prefacio: ninguno todavia   (mejoras que pasaron: %d)" % ID)
        print("su base (lecturas sin palabra de prueba): %d, %d a favor (%s)" % (N0, K0, pct(K0, N0)))
    c = label(casa, "prefacio-cuenta")
    if os.path.exists(c):
        d = open(c, "rb").read(); rows = [(struct.unpack_from("<2q", d, i), i // 16 + 1) for i in range(0, len(d) - 15, 16)]
        tried = [(n, k, w) for (n, k), w in rows if n > 0]
        print("palabras probadas: %d (lecturas de prueba: %d); anticuerpos: %d; en su prefacio: %d" % (
            len(tried), sum(n for n, k, w in tried), sum(1 for (n, k), w in rows if n == -1), sum(1 for (n, k), w in rows if n == -2)))
        print("ni mejoran ni la enferman (apartadas): %d; en prueba ahora: %s" % (sum(1 for (n, k), w in rows if n == -3), ("la palabra %d" % st[6]) if st is not None and st[6] else "ninguna"))
        for n, k, w in sorted(tried, key=lambda t: -(t[1] + 1) / (t[0] + 2))[:10]:
            print("    palabra %d: %d lecturas, %d a favor (%s)" % (w, n, k, pct(k, n)))
    diffs = []
    n = 1
    while os.path.exists(label(casa, "mejoras/%06d" % n)):
        d = open(label(casa, "mejoras/%06d" % n), "rb").read()
        if len(d) >= 80: diffs.append(struct.unpack("<10q", d[:80]))
        n += 1
    print("\nmejoras que pasaron: %d" % len(diffs))
    for d in diffs:
        jb, ja, c, n0, k0, n1, k1, lo, hi, i = d
        print("  %06d: probo la palabra %d; prefacio %d -> %d  `%s`" % (i, c, jb, ja, letters(lo & (2**64-1), hi & (2**64-1))))
        print("          sin ella %d/%d a favor (%s), con ella %d/%d (%s)" % (k0, n0, pct(k0, n0), k1, n1, pct(k1, n1)))
    q = label(casa, "prefacio-no")
    if os.path.exists(q):
        d = open(q, "rb").read(); m = len(d) // 40
        print("\nlas que no pasaron: %d" % m)
        for i in range(max(0, m - 10), m):
            c, n0, k0, n1, k1 = struct.unpack_from("<5q", d, 40 * i)
            print("  palabra %d: sin ella %d/%d (%s), con ella %d/%d (%s)" % (c, k0, n0, pct(k0, n0), k1, n1, pct(k1, n1)))
    n = label(casa, "prefacio-prueba")
    if os.path.exists(n) and os.path.getsize(n) >= 8:
        v = struct.unpack("<q", open(n, "rb").read(8))[0]
        if v > 0: print("\nnota de vacuna: la palabra %d esta dicha en su cuerpo ahora (si nace con esta nota, es su anticuerpo)" % v)
        if v < 0: print("\nnota de vacuna: cayo al nacer con su prefacio dicho en su cuerpo; vive sin el en el cuerpo hasta --deshacer")
    if "--deshacer" in sys.argv:
        if not diffs or st is None: print("\nnada que deshacer"); return
        jb, ja = diffs[-1][0], diffs[-1][1]
        if st[0] != ja: print("\nsu prefacio (%d) no es el de su ultima mejora (%d): no se toca" % (st[0], ja)); return
        lo = hi = 0
        if jb:
            pal = open(label(casa, "palabras"), "rb").read(); lo, hi = struct.unpack_from("<2q", pal, 16 * (jb - 1))
        st[0] = jb; st[9] = lo; st[10] = hi
        open(p, "r+b").write(struct.pack("<15q", *st))
        n = label(casa, "prefacio-prueba")      # (the vaccine's note: -1 = she fell at birth with that preface said in her body)
        if os.path.exists(n): open(n, "r+b").write(struct.pack("<q", 0))
        print("\ndeshecha la mejora %06d: su prefacio vuelve a ser %d" % (diffs[-1][9], jb))


if __name__ == "__main__":
    main()
