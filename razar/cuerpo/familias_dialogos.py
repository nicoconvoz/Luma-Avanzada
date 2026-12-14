"""familias_dialogos.py <her house>: THE FAMILIES OF HER WORDS, by Razar's pieces (hilos.jsm, "las piezas de las palabras";
documentacion/razar/ciencia-propia-de-razonar.md). A word is cut at every point that leaves a root of three letters or
more; an ending is worth something when it serves two roots or more (what one says is a memory, what two say is a rule).
A word's root is its cut whose ending serves most roots. Words with one same root are one family: "esta", "estas",
"estan" (the Capitan, 2026-12-14: "como estas? como estan? como estais? ... tiene que buscar los parecidos").

Into "familias" of her house: {her print of the word, the root's number}, sixteen bytes each, only words whose family
has two or more. Her print is bw_word's (gen_leer.py): FNV-1a of 64 bits over its letters, a..z as small ones and any
character past ASCII as its base letter. gen_leer.py, fam_ramas: each word he says brings its family, and a word of a
line that is of his word's family counts in its place."""
import collections, os, re, struct, sys, unicodedata

FNVO, FNVP, M = 0xCBF29CE484222325, 0x100000001B3, (1 << 64) - 1


def base(ch):
    b = unicodedata.normalize("NFD", ch)[0]
    return b if "a" <= b <= "z" else ch


def palabras(t):
    """Her words: runs of letters, a..z of either size or any character past ASCII (bw_letter)."""
    return re.findall(r"[a-z\u0080-\U0010ffff]+", t.lower())


def huella(w):
    h = FNVO
    for ch in w:
        c = ord(base(ch)) if ord(ch) >= 128 else ord(ch)
        h = ((h ^ c) * FNVP) & M
    return h


if __name__ == "__main__":
    casa = sys.argv[1]
    cnt = collections.Counter()
    for f in os.listdir(casa):
        try: n = bytes.fromhex(f).decode("utf-8")
        except Exception: continue
        if n.startswith(("elibro-", "dialogo")) or n == "charla-libros":
            cnt.update(palabras(open(os.path.join(casa, f), "rb").read().decode("utf-8", "replace")))
    # as she hears them: one word per print, its letters by their base
    voc = {"".join(base(c) for c in w) for w in cnt}
    raices_de = collections.defaultdict(set)
    for w in voc:
        for k in range(3, len(w)):
            raices_de[w[k:]].add(w[:k])
    vale = {e for e, r in raices_de.items() if len(r) >= 2}
    fam = collections.defaultdict(list)
    for w in voc:
        cortes = [(len(raices_de[w[k:]]), k) for k in range(3, len(w)) if w[k:] in vale]
        if cortes:
            fam[w[:max(cortes)[1]]].append(w)
    out, nf = [], 0
    for r, ws in fam.items():
        if len(ws) < 2: continue
        nf += 1
        for w in ws: out.append(struct.pack("<QQ", huella(w), huella(r)))
    open(os.path.join(casa, "familias".encode().hex()), "wb").write(b"".join(out))
    print("familias: %d familias, %d palabras de %d" % (nf, len(out), len(voc)))
