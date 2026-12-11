"""estructuras.py [side] [her house]: HER CUBE, WIRED FIVE WAYS (the Capitan, 2026-12-10: "con su cubo de 48 aplicarle
la dispersa, la jerarquica y las demas, pero siempre con el cubo"; "sin cubo no hay Luma"). The five names are Yui's;
each is applied TO her cube: its pieces, its floor and the face that answers stay, and only who is next to whom
changes. Written into "estructuras" of her house as her school's order 11 takes them (every piece in its order, its six
neighbors in 21 bits each, 1FFFFFh none; the input organs given as 0: her cube, no adapter). Fixed recipes from fixed
seeds: the same every time. The numbers of each recipe are CRITERION, not measured; said in estructuras.json.
  1 dispersa    each link between two pieces is kept one time in two
  2 jerarquica  the links up and down are all kept; the links sideways, one in three: levels. (It was one in eight:
                measured 2026-12-10 with side 48, no note reached the face that answers in 3,851 rounds. A note that
                goes out on its way up needs a way round, and sideways is where it is.)
  3 circular    the borders are joined (x with x, y with y: a ring both ways), and one piece in fifty has one sideways
                link changed for a piece anywhere on its layer (crossed links, one way only)
  4 modular     six blocks (three along x, two along y, the whole height): inside a block every link; between blocks,
                one in sixteen
  5 caotica     every piece has its own share of links it keeps (from a fifth to all, by its luck; a link is kept by
                the stingier of its two pieces), and one piece in twenty has a link changed for a piece anywhere
Its weights are not touched: they are the ones the cube is born with, already uneven (0 to 255 by its seed)."""
import json, os, random, struct, sys

SIDE = int(sys.argv[1]) if len(sys.argv) > 1 else 48
CASA = sys.argv[2] if len(sys.argv) > 2 else "E:/Luma/casa"
N, N2 = SIDE, SIDE * SIDE; PP = N2 * N; NONE = (1 << 21) - 1
DIRS = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))


def idx(x, y, z): return x + N * y + N2 * z


def cube(wrap=False):
    nb = [[NONE] * 6 for _ in range(PP)]
    for z in range(N):
        for y in range(N):
            for x in range(N):
                i = idx(x, y, z)
                for d, (dx, dy, dz) in enumerate(DIRS):
                    a, b, c = x + dx, y + dy, z + dz
                    if wrap and dz == 0: a %= N; b %= N
                    if 0 <= a < N and 0 <= b < N and 0 <= c < N: nb[i][d] = idx(a, b, c)
    return nb


def cut(nb, keep):                                   # keep(i, j, d) decides each link once, for both its ends
    for i in range(PP):
        for d in (0, 2, 4):
            j = nb[i][d]
            if j != NONE and not keep(i, j, d): nb[i][d] = NONE; nb[j][d + 1] = NONE


def cross(nb, r, one_in, same_layer):
    for i in range(PP):
        if r.randrange(one_in) == 0:
            d = r.randrange(4); z = i // N2
            nb[i][d] = (z * N2 + r.randrange(N2)) if same_layer else r.randrange(PP)


def dispersa():
    r = random.Random(1); nb = cube(); cut(nb, lambda i, j, d: r.random() < 0.5); return nb


def jerarquica():
    r = random.Random(2); nb = cube(); cut(nb, lambda i, j, d: d == 4 or r.random() < 1 / 3); return nb


def circular():
    r = random.Random(3); nb = cube(wrap=True); cross(nb, r, 50, True); return nb


def modular():
    r = random.Random(4); nb = cube()
    blk = lambda i: ((i % N) * 3 // N, ((i // N) % N) * 2 // N)
    cut(nb, lambda i, j, d: blk(i) == blk(j) or r.random() < 1 / 16); return nb


def caotica():
    r = random.Random(5); nb = cube(); share = [0.2 + 0.8 * r.random() for _ in range(PP)]
    cut(nb, lambda i, j, d: r.random() < min(share[i], share[j])); cross(nb, r, 20, False); return nb


shapes = (("dispersa", dispersa), ("jerarquica", jerarquica), ("circular", circular), ("modular", modular), ("caotica", caotica))
blob = struct.pack("<Q", len(shapes)); desc = []; full = sum(1 for row in cube() for v in row if v != NONE)
for name, make in shapes:
    nb = make(); w = []
    for row in nb: w += [row[0] | row[1] << 21 | row[2] << 42, row[3] | row[4] << 21 | row[5] << 42]
    blob += struct.pack("<2Q", PP, 0) + struct.pack("<%dQ" % len(w), *w)
    deg = [sum(1 for v in row if v != NONE) for row in nb]; links = sum(deg)
    desc.append({"nombre": name, "piezas": PP, "enlaces": links, "enlaces_del_cubo_entero": full, "parte_que_queda": round(links / full, 3),
                 "piezas_sin_vecinos": deg.count(0), "piezas_con_un_vecino": deg.count(1)})
    print("%-11s enlaces %7d de %7d (%3.0f %%) | piezas sin vecinos %6d | con uno solo %6d" % (name, links, full, 100 * links / full, deg.count(0), deg.count(1)))
open(os.path.join(CASA, "estructuras".encode().hex()), "wb").write(blob)
json.dump({"lado_del_cubo": SIDE, "formas": desc}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "estructuras.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
