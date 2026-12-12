"""pasos_dialogos.py: THE STEPS OF HER REPERTOIRE, BY RAZAR'S CHAINING (razar/cardumen/encadena.jsm, 2026-11-08: "si a es
padre de b y b es padre de c, entonces a es abuelo de c"; the Capitan, 2026-12-12: "si sabe que su papa soy yo y que Nico
vive en Junin, si le pregunto donde vive su papa deberia saberlo"; "no reinventes la rueda"). Encadena's rule, as it is:
a question is a case of its kind, the kind being its words with its entity as a place (the entity: a word of the
question its answer says). A kind is a STEP when two cases or more say it (what one says is a memory, what two say is a
rule) and, among its answers' words, besides the entity's, exactly one place changes from case to case: that one is
where the answer is. The answers of one step are the entities of the next. Writes "pasos" in her house: for each case
of each step {the word before the entity in the question, the entity, the answer}, sixteen bits each, as gen_leer.py
hears words (g7_print); she chains by them when her school does not know his line (G10)."""
import collections, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dialogos_juego as d


def pasos(pares):
    clases = collections.defaultdict(list)
    for q, a in pares:
        qw, aw = d.palabras(q), d.palabras(a)
        for i, e in enumerate(qw):
            if e not in aw or i == 0: continue
            clases[(tuple(qw[:i]), tuple(qw[i + 1:]))].append((qw, i, e, aw))
    out = []
    for (izq, der), casos in clases.items():
        if len({c[2] for c in casos}) < 2: continue                       # two cases: a rule, not a memory
        por_largo = collections.defaultdict(list)
        for c in casos: por_largo[len(c[3])].append(c)
        for n, cs in por_largo.items():
            if len({c[2] for c in cs}) < 2: continue
            lugares = [j for j in range(n) if len({c[3][j] for c in cs}) > 1]
            ent = {j for j in lugares if all(c[3][j] == c[2] for c in cs)}
            resto = [j for j in lugares if j not in ent]
            if len(resto) != 1: continue                                  # exactly one place changes: the answer
            for c in cs: out.append((izq[-1], c[2], c[3][resto[0]], " ".join(izq) + " _ " + " ".join(der)))
    return out


if __name__ == "__main__":
    lotes, casa = sys.argv[1], sys.argv[2]
    pares = [l.lstrip(">").split("|", 1) for f in sorted(os.listdir(lotes)) if f.startswith("lote-")
             for l in open(os.path.join(lotes, f), encoding="utf-8").read().splitlines() if "|" in l]
    vv = os.path.join(casa, "dialogos-vivos".encode().hex())
    if os.path.exists(vv): pares += [l.split("|", 1) for l in open(vv, encoding="utf-8", errors="replace").read().splitlines() if "|" in l]
    P = pasos(pares)
    open(os.path.join(casa, "pasos".encode().hex()), "wb").write(b"".join(struct.pack("<3Q", d.fnv16(a), d.fnv16(e), d.fnv16(r)) for a, e, r, k in P))
    print("pasos: %d casos" % len(P))
    for a, e, r, k in P: print("  %-24s %s %s -> %s" % (k, a, e, r))
