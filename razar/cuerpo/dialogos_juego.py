"""dialogos_juego.py <preguntas.txt> <nunca_vistas.txt> [her house]: her game's test 5, QUESTIONS (gen_leer.py: G6).
Written outside her, as the sheet of signs is cut outside her (senas.py).

  preguntas.txt     one a line: question|the answer that orients it. The things of the game, in their order. A line
                    that begins with ">" goes on the little talk of the line before: its CONTEXT is that line's answer
                    ("dialogos-c"; the Capitan, 2026-12-12: "la solucion fue contexto").
  nunca_vistas.txt  one a line: a question she never practised|the practised question it means (its text, as above).

A question is said BY ITS OWN WORDS: lower case, without accents or signs, its three longest words (the ones that
say most of it; with fewer words they repeat), each sixteen bits (FNV-1a of its letters), one piece of her floor
each (gj_piezas). Two questions that share a word share a piece; that is all the game is given to understand a
question it never heard. Writes "dialogos" in her house: K prints of 8 bytes, then {print, thing} for each one never
practised; "dialogos-r", the answer of each, a line as long as it is; and says what to put in "juego" (mode 5, K, and P as its twenty-third word)."""
import os, re, struct, sys, unicodedata


def palabras(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")
    return re.findall(r"[a-z0-9]+", t)


def fnv16(w):
    h = 0x811C9DC5
    for b in w.encode():
        h = ((h ^ b) * 0x01000193) & 0xFFFFFFFF
    return (h ^ (h >> 16)) & 0xFFFF


def huella(t):
    ws = palabras(t)
    if not ws: raise SystemExit("una pregunta sin palabras: %r" % t)
    tres = sorted(range(len(ws)), key=lambda i: (-len(ws[i]), i))[:3]
    tres = [ws[i] for i in sorted(tres)]
    while len(tres) < 3: tres.append(tres[len(tres) % len(ws)])
    return fnv16(tres[0]) | fnv16(tres[1]) << 16 | fnv16(tres[2]) << 32, tres


def main(a):
    casa = a[2] if len(a) > 2 else "E:/Luma/casa"
    crudo = [l for l in open(a[0], encoding="utf-8").read().splitlines() if "|" in l]
    pares, ctx = [], []
    for l in crudo:
        sigue = l.startswith(">"); q, r_ = l.lstrip(">").strip().split("|", 1)
        ctx.append(pares[-1][1] if sigue and pares else ""); pares.append([q, r_])
    nuevas = [l.split("|", 1) for l in open(a[1], encoding="utf-8").read().splitlines() if "|" in l]
    idx = {}
    for k, (p, _) in enumerate(pares): idx.setdefault(palabras(p).__str__(), k)
    out = b""
    # THE SENTENCE IS AN ATOM (gen_leer.py, G9_T): two questions with the same answer share a place, the answer; the later
    # one is said with the first part of the first that has it (its third part), as she does when she learns it at once.
    primera, hs = {}, []
    for k, (p, r) in enumerate(pares):
        h, t = huella(p); clave = r.replace("\n", " ").strip().encode("utf-8")
        if clave in primera: h = (h & 0xFFFFFFFF) | (hs[primera[clave]] & 0xFFFF) << 32
        else: primera[clave] = k
        hs.append(h); out += struct.pack("<Q", h); print("%2d %-38s %s" % (k, p, " ".join(t)))
    for n, p in nuevas:
        k = idx.get(palabras(p).__str__())
        if k is None: raise SystemExit("no es una de las preguntas: %r" % p)
        h, t = huella(n); out += struct.pack("<2Q", h, k); print("   %-38s -> %2d  %s" % (n, k, " ".join(t)))
    open(os.path.join(casa, "dialogos".encode().hex()), "wb").write(out)
    # the answers, one a line, each as long as it is (gen_leer.py, G7 and G9_AT: "si es corta, corta; si es larga, larga")
    ans = b"".join(r.replace("\n", " ").strip().encode("utf-8") + b"\n" for _, r in pares)
    open(os.path.join(casa, "dialogos-r".encode().hex()), "wb").write(ans)
    # the context of each (0: none), then of each never practised (none yet): gen_leer.py, G8
    cx = b"".join(struct.pack("<Q", huella(c)[0] if palabras(c) else 0) for c in ctx) + bytes(8 * len(nuevas))
    open(os.path.join(casa, "dialogos-c".encode().hex()), "wb").write(cx)
    print("con contexto: %d de %d" % (sum(1 for c in ctx if c), len(pares)))
    print("K = %d preguntas, P = %d nunca vistas: juego modo 5, K en su segunda palabra, P en la vigesimotercera" % (len(pares), len(nuevas)))


if __name__ == "__main__":
    main(sys.argv[1:])
