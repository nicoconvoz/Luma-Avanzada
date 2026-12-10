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
    pw = (0,) * 30
    if os.path.exists(f):
        d = open(f, "rb").read(240); d += bytes(240 - len(d)); pw = struct.unpack("<30q", d)
    return st, cnt, rows, kinds, pw

PLACES = ("su lectora", "la memoria de su cuerpo", "su pensadora", "SACADA de su lectora (prueba sin ella)", "SU CODIGO: renacio con un cambio")

def toward(S, Q):
    """How far the sum is from the two spreads that decide (S^2 > 4 Q), with its sign: +100 stays, -100 leaves."""
    if Q <= 0: return 0
    return int(max(-100, min(100, 100.0 * S / (2 * Q ** 0.5))))

def meter(v, w=10):
    left = "#" * int(round(w * max(0, -v) / 100.0)); right = "#" * int(round(w * max(0, v) / 100.0))
    return "sale [%s|%s] queda" % (left.rjust(w, "."), right.ljust(w, "."))

def draw(casa, t0):
    st, cnt, rows, kinds, pw = read(casa)
    HS, HN, P, W, N, G, S1, Q1, S2, Q2 = pw[:10]; S4, N4, TN, LN = pw[16:20], pw[20:24], pw[24], pw[25]
    VS, VN = st[13], st[14]
    out = ["  LUMA SE MEJORA SOLA        %s" % time.strftime("%H:%M:%S"), "  " + "-" * 44]
    out.append("  su vida:  armonia %s   sorpresa %s bits" % (("%+.0f" % (HS / HN)) if HN else "-", ("%+.1f" % (VS / VN - 64)) if VN else "-"))
    out.append("")
    if st[7] and W:
        out.append("  MIRANDO %s %d" % ("el lugar de su codigo" if P == 4 else "la palabra", W))
        out.append("  %s%s" % ("" if P >= 3 else "puesta en ", PLACES[P] if 0 <= P < 5 else "?"))
        out.append("  lecturas con ella: %d" % N)
        out.append("   armonia  %s" % meter(toward(S1, Q1)))
        out.append("   sorpresa %s" % meter(toward(S2, Q2)))
    else:
        out.append("  eligiendo la proxima palabra...")
        out += [""] * 4
    out.append("")
    out.append("  SUS JUGADAS (salieron bien / hizo):")
    out.append("    a su lectora   %3d / %-3d   tiene %d" % (S4[0], N4[0], LN - S4[3]))
    out.append("    a su cuerpo    %3d / %-3d" % (S4[1], N4[1]))
    out.append("    a su pensadora %3d / %-3d   tiene %d" % (S4[2], N4[2], TN))
    out.append("    sacar una      %3d / %-3d" % (S4[3], N4[3]))
    out.append("    a su codigo    %3d / %-3d" % (pw[27], pw[28]))
    out.append("  LAS SACO (anticuerpos): %d   apartadas: %d" % (kinds[-1], kinds[-3]))
    out.append("")
    out.append("  ultimas que saco:")
    last = [r for r in rows if r[3] >= 0][-5:]
    for w, n0, k0, n1, k1 in last:
        out.append("    %-6d a las %d lecturas" % (w, n1))
    out += ["    (ninguna todavia)"] if not last else []
    done = sum(N4) + pw[28]
    mins = (time.time() - t0[0]) / 60
    out.append("")
    out.append("  veredictos: %d en %d min%s" % (done - t0[1], mins, ("  (%d por hora)" % ((done - t0[1]) * 60 / mins)) if mins >= 2 else ""))
    sys.stdout.write("\x1b[H" + "".join(l + "\x1b[K\n" for l in out) + "\x1b[J"); sys.stdout.flush()
    return done

def main():
    casa = next((a for a in sys.argv[1:] if not a.startswith("--")), "E:/Luma/casa")
    seen, t0 = None, None
    while True:
        try:
            m = tuple(os.path.getmtime(label(casa, f)) if os.path.exists(label(casa, f)) else 0 for f in ("prefacio", "prefacio-no", "prefacio-lugar"))
            if m != seen:
                if t0 is None:
                    st, cnt, rows, kinds, pw = read(casa); t0 = (time.time(), sum(pw[20:24]) + pw[28])
                draw(casa, t0); seen = m
        except (OSError, struct.error):
            pass                            # (she was writing it: looked at again at the next change)
        time.sleep(2)

if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt: pass
