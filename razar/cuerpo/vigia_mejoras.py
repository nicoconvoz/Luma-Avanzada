"""vigia_mejoras.py [her house]: what Luma is trying on herself, live (gen_leer.py: HER PREFACE). It only reads, and it
looks again only when her files change (a stat every two seconds: nothing is read or drawn while nothing happened)."""
import os, struct, sys, time

def label(casa, name): return os.path.join(casa, name.encode().hex())
def pct(k, n): return "%5.1f %%" % (100.0 * k / n) if n else "    - "
def bar(k, n, w=14):
    f = int(round(w * k / n)) if n else 0
    return "[" + "#" * f + "." * (w - f) + "]"

def read(casa):
    st = struct.unpack("<15q", open(label(casa, "prefacio"), "rb").read(120))
    c = open(label(casa, "prefacio-cuenta"), "rb").read() if os.path.exists(label(casa, "prefacio-cuenta")) else b""
    cnt = lambda w: struct.unpack_from("<2q", c, (w - 1) * 16) if 0 < w and len(c) >= w * 16 else (0, 0)
    no = open(label(casa, "prefacio-no"), "rb").read() if os.path.exists(label(casa, "prefacio-no")) else b""
    rows = [struct.unpack_from("<5q", no, i) for i in range(0, len(no) - 39, 40)]
    kinds = {-1: 0, -2: 0, -3: 0, -4: 0}
    for i in range(0, len(c) - 15, 16):
        n = struct.unpack_from("<q", c, i)[0]
        if n in kinds: kinds[n] += 1
    f = label(casa, "prefacio-lugar")
    pw = struct.unpack("<16q", open(f, "rb").read(128)) if os.path.exists(f) and os.path.getsize(f) >= 128 else (0,) * 16
    return st, cnt, rows, kinds, pw

PLACES = ("su lectora", "la memoria de su cuerpo")

def toward(S, Q):
    """How far the sum is from the two spreads that decide (S^2 > 4 Q), with its sign: +100 stays, -100 leaves."""
    if Q <= 0: return 0
    return int(max(-100, min(100, 100.0 * S / (2 * Q ** 0.5))))

def meter(v, w=10):
    left = "#" * int(round(w * max(0, -v) / 100.0)); right = "#" * int(round(w * max(0, v) / 100.0))
    return "sale [%s|%s] queda" % (left.rjust(w, "."), right.ljust(w, "."))

def draw(casa, t0):
    st, cnt, rows, kinds, pw = read(casa)
    J, _, N0, K0 = st[:4]
    HS, HN, P, W, N, G, S1, Q1, S2, Q2, PS0, PS1, PN0, PN1 = pw[:14]
    out = ["", "  LUMA SE MEJORA SOLA            %s" % time.strftime("%H:%M:%S"), "  " + "-" * 52]
    out.append("  su vida: a favor %s   armonia media %s" % (pct(K0, N0).strip(), ("%+.0f" % (HS / HN)) if HN else "-"))
    out.append("")
    if st[7] and W:
        out.append("  MIRANDO la palabra %d en %s" % (W, PLACES[P] if 0 <= P < 2 else "?"))
        out.append("      lecturas con ella: %d  (a favor %s)" % (N, pct(G, N).strip()))
        out.append("      armonia  %s" % meter(toward(S1, Q1)))
        out.append("      sorpresa %s" % meter(toward(S2, Q2)))
    else:
        out.append("  eligiendo la proxima palabra...")
    out.append("")
    out.append("  donde las pone (se quedaron / puso):")
    out.append("      su lectora %d / %d     su cuerpo %d / %d" % (PS0, PN0, PS1, PN1))
    out.append("  en su lectora: %d   en su cuerpo: %d" % (kinds[-2], kinds[-4]))
    out.append("  anticuerpos: %d   apartadas: %d" % (kinds[-1], kinds[-3]))
    out.append("")
    out.append("  las que saco (palabra: su vida -> con ella):")
    for w, n0, k0, n1, k1 in rows[-10:]:
        n = cnt(w)[0]
        what = "ANTIC." if n == -1 else ("apart." if n == -3 else "      ")
        if n1 < 0: out.append("   %-6d %s se durmio o cayo con ella" % (w, what))
        else: out.append("   %-6d %s %s ->%s (%d lect.)" % (w, what, pct(k0, n0), pct(k1, n1), n1))
    if not rows: out.append("    (ninguna todavia)")
    done = len(rows) + PS0 + PS1
    out.append("")
    out.append("  veredictos desde que abriste: %d en %d min" % (done - t0[1], (time.time() - t0[0]) / 60))
    out.append("  (se actualiza cuando ella cambia algo)")
    os.system("cls" if os.name == "nt" else "clear")
    print("\n".join(out), flush=True)
    return done

def main():
    casa = next((a for a in sys.argv[1:] if not a.startswith("--")), "E:/Luma/casa")
    seen, t0 = None, None
    while True:
        try:
            m = tuple(os.path.getmtime(label(casa, f)) if os.path.exists(label(casa, f)) else 0 for f in ("prefacio", "prefacio-no", "prefacio-lugar"))
            if m != seen:
                if t0 is None:
                    st, cnt, rows, kinds, pw = read(casa); t0 = (time.time(), len(rows) + pw[10] + pw[11])
                draw(casa, t0); seen = m
        except (OSError, struct.error):
            pass                            # (she was writing it: looked at again at the next change)
        time.sleep(2)

if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt: pass
