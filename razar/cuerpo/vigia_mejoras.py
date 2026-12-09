"""vigia_mejoras.py [her house]: what Luma is trying on herself, live (gen_leer.py: HER PREFACE). It only reads, and it
looks again only when her files change (a stat every two seconds: nothing is read or drawn while nothing happened)."""
import os, struct, sys, time

def label(casa, name): return os.path.join(casa, name.encode().hex())
def pct(k, n): return "%5.1f %%" % (100.0 * k / n) if n else "    - "
def bar(k, n, w=30):
    f = int(round(w * k / n)) if n else 0
    return "[" + "#" * f + "." * (w - f) + "]"

def read(casa):
    st = struct.unpack("<15q", open(label(casa, "prefacio"), "rb").read(120))
    c = open(label(casa, "prefacio-cuenta"), "rb").read() if os.path.exists(label(casa, "prefacio-cuenta")) else b""
    cnt = lambda w: struct.unpack_from("<2q", c, (w - 1) * 16) if 0 < w and len(c) >= w * 16 else (0, 0)
    no = open(label(casa, "prefacio-no"), "rb").read() if os.path.exists(label(casa, "prefacio-no")) else b""
    rows = [struct.unpack_from("<5q", no, i) for i in range(0, len(no) - 39, 40)]
    kinds = {-1: 0, -2: 0, -3: 0}
    for i in range(0, len(c) - 15, 16):
        n = struct.unpack_from("<q", c, i)[0]
        if n in kinds: kinds[n] += 1
    return st, cnt, rows, kinds

def draw(casa, t0):
    st, cnt, rows, kinds = read(casa)
    J, _, N0, K0 = st[:4]; A, ID = st[6], st[8]
    out = ["", "  LUMA SE MEJORA SOLA            %s" % time.strftime("%H:%M:%S"), "  " + "-" * 62]
    out.append("  su prefacio: %s      mejoras que pasaron: %d" % (("la palabra %d" % J) if J else "ninguno todavia", ID))
    out.append("")
    out.append("  como lee hoy (sin palabra):  %5d lecturas  %s %s a favor" % (N0, bar(K0, N0), pct(K0, N0)))
    if st[7]:
        out.append("  EN OBSERVACION: lee en vivo con su mejora nueva. Si empeora, la deshace sola.")
        out.append("      antes leia %s a favor; faltan %d lecturas para decidir" % (pct(st[14], st[13]).strip(), max(0, 64 - N0)))
    elif A:
        n, k = cnt(A)
        out.append("  probando la palabra %-6d   %5d lecturas  %s %s a favor" % (A, max(n, 0), bar(k, max(n, 1)), pct(k, n)))
        need = []
        if n < 16: need.append("le faltan %d lecturas propias" % (16 - n))
        if N0 < 64: need.append("faltan %d lecturas normales para comparar" % (64 - N0))
        out.append("      " + ("; ".join(need) if need else "ya puede haber veredicto: se aparta sola a las 64 si no se distingue"))
    else:
        out.append("  probando: ninguna en este momento")
    out.append("")
    out.append("  anticuerpos (la enfermaban): %d     apartadas (ni fu ni fa): %d     en su prefacio: %d" % (kinds[-1], kinds[-3], kinds[-2]))
    out.append("")
    out.append("  ultimos veredictos que no pasaron (palabra: sin ella -> con ella):")
    for w, n0, k0, n1, k1 in rows[-12:]:
        n = cnt(w)[0]
        what = "ANTICUERPO" if n == -1 else ("apartada  " if n == -3 else "          ")
        if n1 < 0: out.append("    %-7d %s cayo probandola en su cuerpo" % (w, what))
        else: out.append("    %-7d %s %s (%d) -> %s (%d)" % (w, what, pct(k0, n0), n0, pct(k1, n1), n1))
    if not rows: out.append("    (ninguno todavia)")
    out.append("")
    out.append("  veredictos desde que abriste esta ventana: %d en %d min" % (len(rows) + ID - t0[1], (time.time() - t0[0]) / 60))
    out.append("  (se actualiza solo cuando ella cambia algo; Ctrl+C para cerrar)")
    os.system("cls" if os.name == "nt" else "clear")
    print("\n".join(out), flush=True)
    return len(rows) + ID

def main():
    casa = next((a for a in sys.argv[1:] if not a.startswith("--")), "E:/Luma/casa")
    seen, t0 = None, None
    while True:
        try:
            m = tuple(os.path.getmtime(label(casa, f)) if os.path.exists(label(casa, f)) else 0 for f in ("prefacio", "prefacio-no"))
            if m != seen:
                if t0 is None:
                    st, cnt, rows, kinds = read(casa); t0 = (time.time(), len(rows) + st[8])
                draw(casa, t0); seen = m
        except (OSError, struct.error):
            pass                            # (she was writing it: looked at again at the next change)
        time.sleep(2)

if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt: pass
