"""IN A COMA (2026-12-09), kept with its reason: the Capitan does not want a workshop outside her that shortens code
("yo no busco el MDL, busco la comprension y la evolucion sin asistencia"). It stays only as a ruler: measured on her
body of 91.055 instructions it found 301 spare parts saving 547 (0,6 %), 41 of them built by her own gears; that
number is a ceiling (it was taken before runs were cut where a jump lands). It wakes if she ever needs to be checked
from outside.

autopartes.py <program>... [--casa <her house>] [--informe <out.md>]: the workshop where Luma's legos become
spare parts of the code that runs (the Capitan, 2026-12-09: "quiero que ella arme autopartes de su propio SO, de Razar,
incluso de Luma"; "ya sabemos que fabrica buenos organos, vamos por todo").

ONE RULE (ideas.md 2, "a kernel that rewrites itself"): a piece of code may be replaced by another one only if the new
one is SHORTER and leaves THE SAME in every register anyone will still read. Nothing else decides.

  - The pieces are the straight runs of a Janax program that only reckon (registers and constants; no memory, no jump,
    no call): one way in, one way out, so a spare part fits where the old one was (the same cut engranajes.py makes).
  - What must stay the same: a register written by the piece is still needed if the rest of its run reads it before
    writing it again, or if the run ends without writing it again (after the run nobody here knows who reads it, so it
    is kept: never assumed dead).
  - Who builds the spare part: Luma's own legos first (her gears, file `engranajes` in her house, cut by her from her
    own body, put on the registers of the piece), then single instructions on those registers and constants, then
    two of them in a row when the piece is small enough for the search to end.
  - How it is judged: run on test registers (edges 0, 1, -1, the extremes, and random ones) the old piece and the new
    one must give the same; a candidate that passes a few is checked again on many more. This is TESTING, not a proof:
    it is said so in what it prints. Nothing is put into any code by this program: it only finds and tells.

What it prints: every spare part found (the old piece, the new one, who built it: one of her gears or a single
instruction), how many instructions each saves and how many times that piece is said in the code.
--memoria <file>: keeps what was already searched (a piece and what must stay -> its spare part or none), so a second
run only searches what is new."""
import collections, itertools, os, pickle, random, struct, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engranajes as E

M = (1 << 64) - 1
SIGN = 1 << 63


def sx(v):
    return v - (1 << 64) if v & SIGN else v


def step(x, R):
    """one instruction of the Janax language that only reckons, on the registers R (a list of 16 ints), in place"""
    op, rd = x[0], x[1]
    if op == 0x01: R[rd] = x[2] & M; return
    if op == 0x0F: R[rd] = ((R[rd] << 16) | (x[2] & 0xFFFF)) & M; return
    a, b = R[x[2]], R[x[3]]
    if op == 0x02: r = a + b
    elif op == 0x03: r = a - b
    elif op == 0x04: r = a * b
    elif op == 0x05:
        sa, sb = sx(a), sx(b)
        if sb == 0: r = 0
        elif sb == -1: r = -sa
        else:
            q = abs(sa) // abs(sb); r = q if (sa < 0) == (sb < 0) else -q
    elif op == 0x06: r = a << (b & 63)
    elif op == 0x07: r = a >> (b & 63)
    elif op == 0x08: r = sx(a) >> (b & 63)
    elif op == 0x09: r = a & b
    elif op == 0x0A: r = a | b
    elif op == 0x0B: r = a ^ b
    else: raise ValueError(op)
    R[rd] = r & M


def run(seq, R):
    R = list(R)
    for x in seq: step(x, R)
    return R


EDGES = [0, 1, M, SIGN, SIGN - 1, 2, 63, 64, 0xFFFF, 0x8000]


def tests(n, seed):
    rnd = random.Random(seed); out = []
    for i in range(n):
        R = []
        for r in range(16):
            c = rnd.random()
            R.append(rnd.choice(EDGES) if c < 0.35 else rnd.getrandbits(rnd.choice((8, 16, 32, 64))))
        out.append(R)
    return out


QUICK = tests(6, 1)
SURE = tests(2000, 2)


def regs_of(x):
    """(read, written)"""
    op = x[0]
    if op == 0x01: return (), (x[1],)
    if op == 0x0F: return (x[1],), (x[1],)
    return (x[2], x[3]), (x[1],)


def live_after(rest):
    """the registers the rest of the run still needs (read before written, or never written again: kept)"""
    written = set(); need = set()
    for x in rest:
        rd, wr = regs_of(x)
        for r in rd:
            if r not in written: need.add(r)
        written.update(wr)
    return need | (set(range(16)) - written)


def her_gears(casa):
    """her gears as she keeps them (organo.inc ORGGT): 128 bytes each, how many instructions, then each as a word"""
    path = os.path.join(casa, "engranajes".encode().hex())
    if not os.path.exists(path): return []
    data = open(path, "rb").read(); out = []
    for i in range(0, len(data) - 127, 128):
        n = struct.unpack_from("<Q", data, i)[0]
        if not 1 <= n <= 15: continue
        g = []
        for j in range(n):
            w = struct.unpack_from("<Q", data, i + 8 + 8 * j)[0]
            op, rd = w & 255, w >> 8 & 15
            if op in (0x01, 0x0F):
                imm = w >> 16 & 0xFFFF
                g.append((op, rd, imm - 0x10000 if op == 0x01 and imm >= 0x8000 else imm))
            elif op in E.THREE and op not in E.MEMORY:
                g.append((op, rd, w >> 12 & 15, w >> 16 & 15))
            else:
                g = None; break
        if g: out.append((len(out) + 1, tuple(g)))
    return out


def put_on(g, names):
    """a gear with its registers 0, 1, 2... put on the registers `names`"""
    out = []
    for x in g:
        if x[0] in (0x01, 0x0F): out.append((x[0], names[x[1]], x[2]))
        else: out.append((x[0], names[x[1]], names[x[2]], names[x[3]]))
    return tuple(out)


def gear_regs(g):
    return 1 + max(max(x[1], x[2], x[3]) if x[0] not in (0x01, 0x0F) else x[1] for x in g)


OPS3 = (0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08, 0x09, 0x0A, 0x0B)


def singles(regs, consts):
    out = []
    for rd in regs:
        for c in consts: out.append((0x01, rd, c))
        for c in consts:
            if 0 <= c <= 0xFFFF: out.append((0x0F, rd, c))
        for op in OPS3:
            for a in regs:
                for b in regs: out.append((op, rd, a, b))
    return out


def same(seq, live, T, W):
    """does seq leave in the live registers what W says, on every test of T (stops at the first that differs)"""
    for R, w in zip(T, W):
        R = list(R)
        for x in seq: step(x, R)
        for r in live:
            if R[r] != w[r]: return False
    return True


def search(piece, live, gears):
    """piece: instructions on registers 0..k-1 (named by order of use); live: which of them are still needed after it
    -> (the shorter piece, who built it) or None"""
    L = len(piece); k = 1 + max(r for x in piece for part in regs_of(x) for r in part)
    regs = list(range(k)); live = sorted(live)
    WQ = [run(piece, R) for R in QUICK]; WS = None

    def ok(seq):
        nonlocal WS
        if not same(seq, live, QUICK, WQ): return False
        if WS is None: WS = [run(piece, R) for R in SURE]
        return same(seq, live, SURE, WS)
    if ok(()): return (), "nadie: el tramo no cambia nada que se lea"
    # 1. her legos, put on the registers of the piece
    for gid, g in gears:
        if len(g) >= L: continue
        n = gear_regs(g)
        if k ** n > 1300: continue
        for names in itertools.product(regs, repeat=n):
            seq = put_on(g, names)
            if ok(seq): return seq, "su engranaje %d" % gid
    # 2. one instruction
    consts = sorted(set([0, 1, -1] + [x[2] for x in piece if x[0] in (0x01, 0x0F)]))
    S = singles(regs, consts)
    for x in S:
        if ok((x,)): return (x,), "una instruccion"
    # 3. two in a row, if the piece is longer and the search ends (criterion: 400 singles are 160.000 pairs)
    if L >= 3 and len(S) <= 400:
        R0 = QUICK[0]; w0 = WQ[0]
        for x in S:
            Rx = list(R0); step(x, Rx)
            for y in S:
                Ry = list(Rx); step(y, Ry)
                if all(Ry[r] == w0[r] for r in live) and ok((x, y)): return (x, y), "dos instrucciones"
    return None


def canon(piece, live):
    """the piece with its registers named by order of use, and the live ones among them -> (piece, live, the names back)"""
    names = {}; out = []
    def r(x):
        if x not in names: names[x] = len(names)
        return names[x]
    for x in piece:
        if x[0] in (0x01, 0x0F): out.append((x[0], r(x[1]), x[2]))
        else:
            a, b = r(x[2]), r(x[3]); out.append((x[0], r(x[1]), a, b))
    back = [None] * len(names)
    for real, c in names.items(): back[c] = real
    return tuple(out), frozenset(names[x] for x in live if x in names), back


JUMPS = (0x0C, 0x0D, 0x0E, 0x14, 0x18, 0x19, 0x1C)


def runs_of(data):
    """the straight runs of a Janax program that only reckon, CUT AT EVERY PLACE A JUMP OR A CALL GOES TO (a piece has
    one way in: a jump landing in its middle would find half of the old piece gone) -> (runs, how many instructions)"""
    words = struct.unpack("<%dI" % (len(data) // 4), data[:len(data) // 4 * 4])
    land = set()
    for i, w in enumerate(words):
        if (w & 255) in JUMPS:
            d = w >> 16; land.add(i + 1 + (d - 0x10000 if d >= 0x8000 else d))
    pure = lambda w: (w & 255) in E.NAMES and (w & 255) not in E.MEMORY and (w & 255) != 0x05
    runs = []; run = []
    for i, w in enumerate(words):
        if i in land and run: runs.append(run); run = []
        if pure(w): run.append(E.fields(w))
        else:
            if run: runs.append(run)
            run = []
    if run: runs.append(run)
    return runs, len(words)


def text(seq):
    t = []
    for x in seq:
        if x[0] in (0x01, 0x0F): t.append("%s j%d, %d" % (E.NAMES[x[0]], x[1], x[2]))
        else: t.append("%s j%d, j%d, j%d" % (E.NAMES[x[0]], x[1], x[2], x[3]))
    return t


def main():
    argv = sys.argv[1:]; casa = "E:/Luma/casa"; out = None
    if "--casa" in argv: i = argv.index("--casa"); casa = argv[i + 1]; del argv[i:i + 2]
    if "--informe" in argv: i = argv.index("--informe"); out = argv[i + 1]; del argv[i:i + 2]
    memo = None
    if "--memoria" in argv: i = argv.index("--memoria"); memo = argv[i + 1]; del argv[i:i + 2]
    gears = her_gears(casa)
    print("# sus engranajes que solo hacen cuentas: %d (de su casa: %s)" % (len(gears), casa))
    found = collections.OrderedDict(); total_ins = 0; pure_ins = 0
    seen = pickle.load(open(memo, "rb")) if memo and os.path.exists(memo) else {}
    for path in argv:
        data = open(path, "rb").read()
        runs, n = runs_of(data); total_ins += n; pure_ins += sum(map(len, runs))
        for ri, r in enumerate(runs):
            if ri % 500 == 0:
                sys.stderr.write("%s: tramo %d de %d, %d autopartes\n" % (os.path.basename(path), ri, len(runs), len(found))); sys.stderr.flush()
                if memo: pickle.dump(seen, open(memo, "wb"))
            i = 0
            while i < len(r):
                best = None
                for L in range(min(8, len(r) - i), 1, -1):
                    piece = tuple(r[i:i + L])
                    cp, cl, back = canon(piece, live_after(r[i + L:]))
                    key = (cp, cl)
                    if key not in seen: seen[key] = search(cp, cl, gears)
                    if seen[key] is not None:
                        new, who = seen[key]; best = (L, piece, (put_on(new, back), who)); break
                if best:
                    L, piece, (new, who) = best
                    k = (piece, new)
                    if k not in found: found[k] = [who, 0]
                    found[k][1] += 1; i += L
                else:
                    i += 1
    if memo: pickle.dump(seen, open(memo, "wb"))
    lines = []
    saved = sum((len(p) - len(n)) * c for (p, n), (w, c) in found.items())
    lines.append("# %d instrucciones, %d en tramos que solo hacen cuentas; %d autopartes distintas, ahorran %d instrucciones" % (total_ins, pure_ins, len(found), saved))
    lines.append("# verificado con 2.006 registros de prueba por autoparte: es PRUEBA, no demostracion")
    by = collections.Counter()
    for (p, n), (w, c) in sorted(found.items(), key=lambda kv: -(len(kv[0][0]) - len(kv[0][1])) * kv[1][1]):
        by[w.split(" ")[0] + (" " + w.split(" ")[1] if w.startswith("su") else "")] += c
        lines.append("")
        lines.append("autoparte: ahorra %d por vez, %d veces, la armo %s" % (len(p) - len(n), c, w))
        lines += ["    antes: " + t for t in text(p)]
        lines += ["    ahora: " + t for t in text(n)] or ["    ahora: (nada)"]
    lines.insert(2, "# quien las armo: " + ", ".join("%s %d" % kv for kv in by.most_common()))
    s = "\n".join(lines)
    print(s)
    if out: open(out, "w", encoding="utf-8").write(s + "\n")


if __name__ == "__main__":
    main()
