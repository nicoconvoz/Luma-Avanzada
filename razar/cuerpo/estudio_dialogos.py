"""estudio_dialogos.py <lotes folder> <up to lot N> [her house]: HER REPERTOIRE, A PORTION AT A TIME (the Capitan,
2026-12-12: "dejala estudiando de todo sobre todo, dialogos con el cubo, respuestas nuevas, hasta que aprenda a contestar;
anda de a porciones que pueda digerir, nada con 1000, con 30 o 16 como ahora, y que vaya de a poco sumando al
repertorio"). Her questions are lote-00.txt, lote-01.txt, ... (question|answer, one a line, written in good Spanish);
the ones she never practised, nunca-vistas.txt (they mean questions of lot 00). What she learned talking with him
("dialogos-vivos" of her house) comes after the lots, each question once. This writes her game of questions with
every lot up to N ("dialogos", "dialogos-r": dialogos_juego.py) and puts its K in "juego", keeping all else: at her next
birth she learns the new ones with what she knows in its place (gen_leer.py, gro_ok; luma.sh)."""
import glob, os, struct, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dialogos_juego


def main(a):
    carpeta, n = a[0], int(a[1]); casa = a[2] if len(a) > 2 else "E:/Luma/casa"
    lines = []
    for k in range(n + 1):
        f = os.path.join(carpeta, "lote-%02d.txt" % k)
        lines += [l for l in open(f, encoding="utf-8").read().splitlines() if "|" in l]
    # what she learned talking with him (gen_leer.py, G9: "dialogos-vivos", his line|its answer), each question once
    vv = os.path.join(casa, "dialogos-vivos".encode().hex())
    if os.path.exists(vv):
        # (each question once, where it first was; its newest answer wins: she was corrected, gen_leer.py G9_QBUF)
        donde = {dialogos_juego.huella(l.lstrip(">").split("|", 1)[0])[0]: i for i, l in enumerate(lines)}
        for l in open(vv, encoding="utf-8", errors="replace").read().splitlines():
            corr = l.startswith("="); l = l.lstrip("=")      # (a correction of his: only it replaces an answer)
            if "|" not in l or not dialogos_juego.palabras(l.split("|", 1)[0]): continue
            h = dialogos_juego.huella(l.split("|", 1)[0])[0]
            if h in donde and not corr: continue
            if h in donde:
                i = donde[h]; pre = ">" if lines[i].startswith(">") else ""
                lines[i] = pre + lines[i].lstrip(">").split("|", 1)[0] + "|" + l.split("|", 1)[1]
            else: donde[h] = len(lines); lines.append(l.replace(">", ""))
    t = os.path.join(tempfile.gettempdir(), "luma-preguntas.txt"); open(t, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    dialogos_juego.main([t, os.path.join(carpeta, "nunca-vistas.txt"), casa])
    p = os.path.join(casa, "juego".encode().hex()); b = bytearray(open(p, "rb").read())
    g = list(struct.unpack("<24q", b[:192])); g[0] = 5; g[1] = len(lines); b[:192] = struct.pack("<24q", *g)
    open(p, "wb").write(b); print("juego: %d preguntas (lotes 00 a %02d)" % (len(lines), n))


if __name__ == "__main__":
    main(sys.argv[1:])
