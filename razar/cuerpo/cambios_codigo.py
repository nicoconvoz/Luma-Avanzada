"""cambios_codigo.py [her house] [her bin folder]: WHAT EACH CHANGE OF HER OWN CODE DOES (the Capitan, 2026-12-10:
"quiero saber que hacen los cambios que se aplica: no quiero cajas negras"). Every record of "codigo-mio" (hers),
"codigo-no" (taken out, or she fell with it) and "codigo-prueba" (being lived) is set beside her source: the routine
it fell in and what that routine is for (its own comment), the instructions that were there and the ones she put,
with the ones around them. It only reads. Her source is luma.jsm with its includes; her body, "luma.limpio" (as her
source says, before any change of hers): the two are checked against each other, instruction by instruction, before
anything is said (an instrument that does not line up says so and stops).
  --bitacora <file.md>   EVERYTHING IS WRITTEN DOWN (the Capitan, 2026-12-10: "la evolucion nunca fue un subido de
                         subida, fue un camino de abismos y montanas y mesetas: dejala que explore, no le impongamos
                         nada, pero documentemos todo"). Every change not yet in that file is added to it, once for
                         each state it reaches (asked, hers, taken out): when, where, what was there, what she put.
                         luma.sh calls it at every birth: nobody has to be there.
  --explicado <file>     one line a change (place, state, routine, before, after), for her lookout's page."""
import os, re, struct, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
import time
ARGS = [a for a in sys.argv[1:]]
def opt(name):
    if name in ARGS:
        i = ARGS.index(name); v = ARGS[i + 1]; del ARGS[i:i + 2]; return v
    return None
BITACORA, EXPLICADO = opt("--bitacora"), opt("--explicado")
CASA = ARGS[0] if len(ARGS) > 0 else "E:/Luma/casa"
BIN = ARGS[1] if len(ARGS) > 1 else os.path.join(CASA, "..", "bin")
OPS = {"jhalt": 0, "jldi": 1, "jadd": 2, "jsub": 3, "jmul": 4, "jdiv": 5, "jshl": 6, "jshr": 7, "jsar": 8, "jand": 9, "jor": 10,
       "jxor": 11, "jjmp": 12, "jjz": 13, "jjnz": 14, "jshi": 15, "jld": 16, "jst": 17, "jldb": 18, "jstb": 19, "jcall": 20,
       "jret": 21, "jsys": 22, "jhost": 23, "jjn": 24, "jjnn": 25, "jldadd": 26, "jldx": 27, "jcall0": 28}
NAME = {v: k for k, v in OPS.items()}
JUMPS = {12, 13, 14, 20, 24, 25, 28}
SAYS = {1: "pone en {d} el número {i}", 2: "{d} = {a} + {b}", 3: "{d} = {a} − {b}", 4: "{d} = {a} × {b}", 5: "{d} = {a} ÷ {b}",
        6: "{d} = {a} corrido {b} bits a la izquierda (multiplica por 2 esa cantidad de veces)",
        7: "{d} = {a} corrido {b} bits a la derecha (divide por 2 esa cantidad de veces)",
        8: "{d} = {a} corrido {b} bits a la derecha, conservando el signo", 9: "{d} = {a} Y {b} (se queda con los bits que están en los dos)",
        10: "{d} = {a} O {b} (junta los bits de los dos)", 11: "{d} = {a} O-exclusivo {b} (los bits en que difieren)",
        15: "corre {d} 16 bits a la izquierda y le suma {i}"}


def label(n): return os.path.join(CASA, n.encode().hex())


def expand(path, out):
    for l in open(path, encoding="utf-8", errors="replace").read().split("\n"):
        m = re.match(r"^\s*include\s+'([^']+)'", l)
        if m:
            q = os.path.normpath(os.path.join(os.path.dirname(path), m.group(1)))
            if not q.endswith("janax.inc"): expand(q, out)       # (janax.inc: the language itself, no code of hers)
            continue
        out.append(l)


def source():
    src = []; expand(os.path.join(AQUI, "luma.jsm"), src); ins = []
    for k, l in enumerate(src):
        t = l.split(";")[0].strip(); m = re.match(r"^(j[a-z0-9]+)\b(?!:)", t)
        if not m: continue
        w = m.group(1)
        if w == "jwcheck": continue                              # (a while's check: a label, no instruction)
        if w == "jfirst":                                        # (her first order: the room's size, then the order)
            size = int(t.split(",")[1].strip().rstrip("h"), 16) if t.strip().endswith("h") else int(t.split(",")[1])
            ins += [(k, t)] * (2 if size < 0x8000 else 3); continue
        ins.append((k, t))
    return src, ins


def dec(w):
    o, rd, ra, rb, imm = w & 255, w >> 8 & 15, w >> 12 & 15, w >> 16 & 15, w >> 16 & 0xFFFF
    n = NAME.get(o, "op%02X" % o)
    if o in (1, 15): return "%s j%d, %d" % (n, rd, imm - 0x10000 if o == 1 and imm >= 0x8000 else imm)
    if o in JUMPS or o in (16, 17, 18, 19, 26): return "%s j%d, j%d, %d" % (n, rd, ra, imm)
    return "%s j%d, j%d, j%d" % (n, rd, ra, rb)


def says(w):
    o, rd, ra, rb, imm = w & 255, w >> 8 & 15, w >> 12 & 15, w >> 16 & 15, w >> 16 & 0xFFFF
    if o == 1 and imm >= 0x8000: imm -= 0x10000
    return SAYS.get(o, "(no es una cuenta)").format(d="j%d" % rd, a="j%d" % ra, b="j%d" % rb, i=imm)


def where(src, k):
    for j in range(k, -1, -1):
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):", src[j])
        if m:
            com = [src[j][src[j].find(";") + 1:].strip()] if ";" in src[j] else []
            for q in range(j + 1, min(j + 6, len(src))):
                if src[q].strip().startswith(";"): com.append(src[q].strip()[1:].strip())
                else: break
            return m.group(1), " ".join(com)
    return "?", ""


def routine(src, k):
    """the nearest label above that carries a comment: the routine's own words about what it is for"""
    for j in range(k, -1, -1):
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*;\s*(.+)", src[j])
        if m:
            com = [m.group(2).strip()]
            for q in range(j + 1, min(j + 8, len(src))):
                if src[q].strip().startswith(";"): com.append(src[q].strip()[1:].strip())
                else: break
            return m.group(1), " ".join(com)
    return "?", ""


def records(name):
    try: d = open(label(name), "rb").read()
    except OSError: return []
    return [struct.unpack_from("<20q", d, i) for i in range(0, len(d) - 159, 160)]


STATE = {"codigo-mio": "ES SUYO: se lo quedó", "codigo-prueba": "LO PIDIÓ: renace con él y se mira", "codigo-no": "NO QUEDÓ: lo sacó, o cayó con él"}


def write(src, ins, W):
    """the log and the lookout's lines: only what is not written yet is added"""
    seen = open(BITACORA, encoding="utf-8").read() if BITACORA and os.path.exists(BITACORA) else ""
    add, lines = [], []
    for name in ("codigo-prueba", "codigo-mio", "codigo-no"):
        for r in records(name):
            p, n = r[1], r[2]
            if name == "codigo-prueba" and r[0] not in (1, 2): continue
            if not 1 <= n <= 8: continue
            era = " ; ".join(dec(x) for x in r[3:3 + n]); pone = " ; ".join(dec(x) for x in r[11:11 + n])
            fits = p + n <= len(W) and all(W[p + k] == r[3 + k] for k in range(n))
            rut, com, lab = ("?", "", "?")
            if fits:
                lab, _ = where(src, ins[p][0]); rut, com = routine(src, ins[p][0])
                if rut == "?": rut = lab
            lines.append("\t".join((str(p), name, rut if fits else "(de un cuerpo anterior)", era, pone)))
            key = "<!-- %s %s %s -->" % (name, " ".join("%08X" % x for x in r[3:3 + n]), " ".join("%08X" % x for x in r[11:11 + n]))
            if key in seen: continue
            b = ["", key, "### %s · lugar %d · %s" % (time.strftime("%Y-%m-%d %H:%M"), p, STATE[name]), ""]
            if fits:
                b += ["- **Dónde:** `%s`%s" % (rut, (" (paso `%s`)" % lab) if lab != rut else ""), "- **Para qué es esa rutina** (su propio comentario): %s" % (com[:500] or "sin comentario"), ""]
                b += ["| | instrucción | qué hace |", "|---|---|---|"]
                for k in range(n):
                    b.append("| antes | `%s` | %s |" % (dec(r[3 + k]), says(r[3 + k]))); b.append("| ahora | `%s` | %s |" % (dec(r[11 + k]), says(r[11 + k])))
                b += ["", "Lo de alrededor:", "", "```"]
                b += [src[ins[q][0]].strip()[:140] for q in range(max(0, p - 4), p)] + ["    >>> acá <<<"] + [src[ins[q][0]].strip()[:140] for q in range(p + n, min(len(ins), p + n + 4))]
                b += ["```"]
            else:
                b += ["- De un cuerpo anterior (su fuente cambió después): el lugar ya no es el mismo y no se puede leer contra la fuente.", "- Había: `%s`" % era, "- Puso: `%s`" % pone]
            add.append("\n".join(b))
    if BITACORA and add:
        head = "" if seen else "# Bitácora de los cambios que Luma le hace a su propio código\n\nSe escribe sola, en cada nacimiento (`cambios_codigo.py --bitacora`). Cada cambio aparece una vez por cada estado al que llega: lo pidió, es suyo, no quedó. No dice si es bueno o malo: dice qué es.\n"
        open(BITACORA, "a", encoding="utf-8").write(head + "\n".join(add) + "\n")
    if EXPLICADO:
        tmp = EXPLICADO + ".tmp"; open(tmp, "w", encoding="utf-8").write("\n".join(lines) + "\n"); os.replace(tmp, EXPLICADO)
    print("bitacora: %d nuevos; explicados: %d" % (len(add), len(lines)))
    return 0


def main():
    src, ins = source()
    b = open(os.path.join(BIN, "luma.limpio"), "rb").read(); W = struct.unpack("<%dI" % (len(b) // 4), b[:len(b) // 4 * 4])
    bad = next((i for i, ((k, t), w) in enumerate(zip(ins, W)) if OPS.get(t.split()[0], -1) != (w & 255) and t.split()[0] in OPS), None)
    print("su fuente: %d instrucciones; su cuerpo: %d; %s" % (len(ins), len(W), "alinean una por una" if bad is None and len(ins) == len(W) else "NO ALINEAN (primer desacuerdo en %s): no digo nada" % bad))
    if bad is not None or len(ins) != len(W): return 1
    if BITACORA or EXPLICADO: return write(src, ins, W)
    for name, what in (("codigo-mio", "ES SUYO (se lo quedó)"), ("codigo-prueba", "LO ESTÁ VIVIENDO"), ("codigo-no", "NO QUEDÓ (lo sacó, o cayó con él)")):
        for r in records(name):
            p, n = r[1], r[2]
            if name == "codigo-prueba" and r[0] not in (1, 2): continue
            if not (1 <= n <= 8) or p + n > len(W): continue
            fits = all(W[p + k] == r[3 + k] for k in range(n))
            print("\n" + "=" * 100); print("%s · lugar %d · %d instrucciones%s" % (what, p, n, "" if fits else "  [de un cuerpo anterior: el lugar ya no es el mismo, no lo leo]"))
            if not fits: continue
            lab, _ = where(src, ins[p][0]); rut, com = routine(src, ins[p][0])
            print("  dentro de: %s%s" % (rut, (" (paso %s)" % lab) if lab != rut else "")); print("  para qué es esa rutina: %s" % (com[:600] or "(sin comentario)"))
            print("  alrededor:")
            for q in range(max(0, p - 5), p): print("      %s" % src[ins[q][0]].strip()[:150])
            for k in range(n):
                print("  ANTES  %-28s %s" % (dec(r[3 + k]), says(r[3 + k]))); print("  AHORA  %-28s %s" % (dec(r[11 + k]), says(r[11 + k])))
            for q in range(p + n, min(len(ins), p + n + 5)): print("      %s" % src[ins[q][0]].strip()[:150])
    return 0


if __name__ == "__main__":
    sys.exit(main())
