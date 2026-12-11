"""estructuras.py [side] [her house]: Yui's five schools (2026-12-10), as shapes her school can take (cardumen_cubo.jsm,
order 9; gen_leer.py: G5). Each is made by a fixed recipe from a fixed seed, so it is the same every time. Written
into "estructuras" of her house, and described in estructuras_sueltas.json beside this file.
  1 dispersa    37 organs, few and irregular connections
  2 jerarquica  19 organs in three levels, connected up and down
  3 circular    54 organs in a ring, local links and some crossed ones
  4 modular     6 groups of 9, dense inside and few links between groups
  5 caotica     31 organs, irregular, uneven
THE ENGINE'S LIMITS, said (Yui: "si una estructura requiere conversiones o adaptadores, hay que registrarlos"):
  - an organ has six neighbors at most;
  - an organ wakes only if it is told enough and no more than half of its neighbors push it at once (her school's
    harmony), so an organ with one neighbor never wakes: every organ here has two at least;
  - the organs that answer do not push; they sit on the layer z = 1 of her cube's numbering and the rest on z = 0,
    the input organs first. Her names reach a shape through the adapter of gen_leer.py (a place of her floor modulo
    the input organs)."""
import json, os, random, struct, sys

SIDE = int(sys.argv[1]) if len(sys.argv) > 1 else 36
CASA = sys.argv[2] if len(sys.argv) > 2 else "E:/Luma/casa"
N2 = SIDE * SIDE


class Shape:
    def __init__(self, name, n_in, n_hid, n_out):
        self.name, self.ni, self.nh, self.no = name, n_in, n_hid, n_out
        self.ids = list(range(n_in + n_hid)) + [N2 + k for k in range(n_out)]
        self.nb = {i: [] for i in self.ids}
    def inp(self, k): return k
    def hid(self, k): return self.ni + k
    def out(self, k): return N2 + k
    def link(self, a, b):
        if a == b or b in self.nb[a] or len(self.nb[a]) >= 6 or len(self.nb[b]) >= 6: return False
        self.nb[a].append(b); self.nb[b].append(a); return True
    def fill(self, rnd, pool):                       # nobody with fewer than two neighbors
        for i in self.ids:
            tries = 0
            while len(self.nb[i]) < 2 and tries < 200:
                self.link(i, rnd.choice(pool)); tries += 1
    def words(self):
        out = []
        for i in self.ids:
            n = self.nb[i] + [0xFFFF] * (6 - len(self.nb[i]))
            out += [i | n[0] << 16 | n[1] << 32 | n[2] << 48, n[3] | n[4] << 16 | n[5] << 32]
        return out


def dispersa():
    r = random.Random(1); s = Shape("dispersa", 13, 12, 12); low = [s.inp(k) for k in range(13)] + [s.hid(k) for k in range(12)]
    for k in range(12): s.link(s.out(k), r.choice(low))
    for i in low:
        for _ in range(r.choice((0, 1, 1, 2))): s.link(i, r.choice(low))
    s.fill(r, low); return s


def jerarquica():
    r = random.Random(2); s = Shape("jerarquica", 9, 6, 4)
    for k in range(9):
        for m in r.sample(range(6), 2): s.link(s.inp(k), s.hid(m))
    for m in range(6):
        for o in r.sample(range(4), 2): s.link(s.hid(m), s.out(o))
    s.fill(r, [s.hid(m) for m in range(6)]); return s


def circular():
    r = random.Random(3); s = Shape("circular", 36, 0, 18); ring = []; a = b = 0
    for k in range(54):
        if k % 3 == 2: ring.append(s.out(b)); b += 1
        else: ring.append(s.inp(a)); a += 1
    for k in range(54): s.link(ring[k], ring[(k + 1) % 54])
    low = [x for x in ring if x < N2]
    for _ in range(9): s.link(r.choice(low), r.choice(low))
    s.fill(r, low); return s


def modular():
    r = random.Random(4); s = Shape("modular", 30, 12, 12); groups = []
    for g in range(6):
        groups.append([s.inp(5 * g + k) for k in range(5)] + [s.hid(2 * g + k) for k in range(2)] + [s.out(2 * g + k) for k in range(2)])
    for grp in groups:
        low = [x for x in grp if x < N2]
        for i in grp:
            for j in r.sample(low, 3): s.link(i, j)
    for g in range(6): s.link(s.hid(2 * g), s.hid(2 * ((g + 1) % 6) + 1))
    s.fill(r, [s.hid(k) for k in range(12)]); return s


def caotica():
    r = random.Random(5); s = Shape("caotica", 10, 11, 10); low = [s.inp(k) for k in range(10)] + [s.hid(k) for k in range(11)]; bag = list(low)
    for i in s.ids:
        for _ in range(r.choice((1, 1, 2, 2, 3, 5))):
            j = r.choice(bag)
            if s.link(i, j): bag += [j, j] + ([i] if i < N2 else [])      # the ones with more get more
    s.fill(r, low); return s


shapes = [dispersa(), jerarquica(), circular(), modular(), caotica()]
blob = struct.pack("<Q", len(shapes)); desc = []
for s in shapes:
    w = s.words(); blob += struct.pack("<2Q", len(s.ids), s.ni) + struct.pack("<%dQ" % len(w), *w)
    deg = [len(v) for v in s.nb.values()]
    desc.append({"nombre": s.name, "organos": len(s.ids), "entradas": s.ni, "ocultos": s.nh, "salidas": s.no, "conexiones": sum(deg) // 2,
                 "vecinos_min": min(deg), "vecinos_max": max(deg), "vecinos": {str(i): v for i, v in s.nb.items()}})
    print("%-11s organos %2d (entran %2d, ocultos %2d, contestan %2d) conexiones %3d vecinos %d..%d" % (s.name, len(s.ids), s.ni, s.nh, s.no, sum(deg) // 2, min(deg), max(deg)))
open(os.path.join(CASA, "estructuras".encode().hex()), "wb").write(blob)
json.dump({"lado_del_cubo": SIDE, "escuelas": desc}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "estructuras_sueltas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
