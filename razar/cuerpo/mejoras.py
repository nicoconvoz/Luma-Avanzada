"""mejoras.py [her house] [--deshacer]: what Luma mended in how she reads, by herself (gen_leer.py: HER PREFACE).

Reads, without touching anything: "prefacio" (her state: the word that stayed, the one being tried and its counts),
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
        J, C, N0, K0, N1, K1, NX, NXH, ID = st[:9]
        print("su prefacio: la palabra %d  `%s`   (mejoras que pasaron: %d)" % (J, letters(st[9] & (2**64-1), st[10] & (2**64-1)), ID) if J else "su prefacio: ninguno todavia   (mejoras que pasaron: %d)" % ID)
        if C:
            print("probando la palabra %d  `%s`" % (C, letters(st[11] & (2**64-1), st[12] & (2**64-1))))
            print("    sin ella: %d lecturas, %d a favor (%s)   con ella: %d lecturas, %d a favor (%s)" % (N0, K0, pct(K0, N0), N1, K1, pct(K1, N1)))
            print("    veredictos a las 256, 1.024 y 4.096 lecturas; lleva %d" % (N0 + N1))
        else:
            print("no esta probando ninguna (espera a que una oracion ascienda a palabra)")
        if NX: print("la que sigue: la palabra %d (armonia %d)" % (NX, NXH))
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
    if "--deshacer" in sys.argv:
        if not diffs or st is None: print("\nnada que deshacer"); return
        jb, ja = diffs[-1][0], diffs[-1][1]
        if st[0] != ja: print("\nsu prefacio (%d) no es el de su ultima mejora (%d): no se toca" % (st[0], ja)); return
        lo = hi = 0
        if jb:
            pal = open(label(casa, "palabras"), "rb").read(); lo, hi = struct.unpack_from("<2q", pal, 16 * (jb - 1))
        st[0] = jb; st[9] = lo; st[10] = hi
        open(p, "r+b").write(struct.pack("<15q", *st))
        print("\ndeshecha la mejora %06d: su prefacio vuelve a ser %d" % (diffs[-1][9], jb))


if __name__ == "__main__":
    main()
