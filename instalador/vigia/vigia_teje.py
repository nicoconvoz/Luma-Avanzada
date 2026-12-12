# vigia_teje.py: A LOOKOUT ON WHAT SHE WEAVES (the Capitan, 2026-12-04: "conviene tener un vigia, no voy a estar dos horas
# mirando el techo; dame algo grafico"). It only reads her house and writes one page, tejido.html, next to this file.
# Her "armonia" is looked at every 30 s (one stat); the page is made again only when that file changed. Every ten
# minutes it looks whether she is running; it ends by itself when she is not (two looks in a row) or after the hours
# given (default 4: criterion). Marks: the lines of "armonia" where each thing began (the last one is by her pace: the
# file keeps no time).
import json, math, os, re, struct, subprocess, sys, time

# Her house: LUMA_CASA if given (the casa folder where she was installed), else Luma Vera's. Her body runs
# from the bin folder beside it.
C = os.environ.get("LUMA_CASA", "E:/Luma/casa").replace(chr(92), "/").rstrip("/") + "/"
BIN = os.path.normpath(os.path.join(C, "..", "bin"))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tejido.html")
H = "0123456789ABCDEF"
MARCAS = [(2885, "juez de armonía"), (3191, "hereda el tejido"), (3420, "teje y anota")]
TEJE = 3420
BLOQUE = 100
# The page reloads itself every 30 s, so it shows only the newest VENTANA bars; the older ones go to fixed pages
# (tejido-1.html is the oldest), each written once when its range is full and never reloaded. 100 bars = 10.000
# readings: criterion, not measurement (one chart then weighs ~27 KB instead of growing without end).
VENTANA = 100
HORAS = float(sys.argv[1]) if len(sys.argv) > 1 else 4.0
PAL = re.compile(r"E[9A-F][1-9A-F]A[1-4A-D]+F")     # a word she ascended, said: a cell of tissue A, its number, an F


def lab(n): return C + n.encode().hex()


def letras(lo, hi):
    v = lo | (hi << 64); s = []
    while v:
        s.append(v & 15); v >>= 4
    return tuple(s)


def tx(k): return "".join(H[x] for x in k)


def leer(otra=True):
    b = open(lab("leido"), "rb").read(); RL = []
    for l in open(lab("recetas"), encoding="latin-1").read().splitlines():
        a = l.split(" = ")[0].split(" ", 1)
        RL.append(tuple(int(x, 16) for x in a[1].strip()) if len(a) > 1 and all(x in H for x in a[1].strip()) else ())
    # (she writes the reading first and the line of its recipe a moment after: a reading seen in between has no name
    # yet, and is looked at again rather than shown blank)
    if otra and sum(1 for i in range(len(b) // 48) if b[48 * i + 15] >> 4 == 15) > len(RL):
        time.sleep(0.5); return leer(False)
    ip = 0; REC = {}
    for i in range(len(b) // 48):
        lo, hi = struct.unpack_from("<QQ", b, 48 * i)
        if hi >> 60 == 15:
            r = RL[ip] if ip < len(RL) else (); ip += 1
        else: r = letras(lo, hi)
        REC[(lo, hi)] = r
    ac = open(lab("acorde"), "rb").read(); cel = {}
    for i in range((len(ac) - 96) // 56):
        lo, hi, N, S, W, E, V = struct.unpack_from("<QQ5q", ac, 96 + 56 * i)
        cel[letras(lo, hi)] = (N, E, V)
    head = struct.unpack_from("<5q2Q4q", ac, 8) if len(ac) >= 96 else (0,) * 11
    try: ver = os.path.getsize(lab("acorde-linaje")) // 32
    except OSError: ver = 0
    a = open(lab("armonia"), "rb").read(); L = []
    for i in range(len(a) // 32):
        lo, hi, raw, d = struct.unpack_from("<QQQq", a, 32 * i); h = raw & 0xFFFFFFFF; s = raw >> 32
        de = (512 - (h << 10) // s) if (s and h) else 0
        L.append((REC.get((lo, hi), ()), 1 if de > 0 else (-1 if de < 0 else 0), de, d))
    # ONLY WHOLE READINGS ARE SHOWN: she writes a reading's harmony first and its name a moment after, so the newest
    # ones may have no name yet. They are not shown blank nor waited for: they are left for the next look, when they
    # are whole (only at the end: a reading in the middle with no name would be a real one, and stays).
    while L and not L[-1][0]: L.pop()
    return L, cel, head, ver


def piezas(r, cel):
    out = []; i = 0; n = len(r)
    while i < n:
        for m in range(min(n - i, n - 1), 1, -1):
            c = cel.get(r[i:i + m])
            if c and c[2] > 0 and c[1] > 0:
                out.append((tx(r[i:i + m]), True)); i += m; break
        else:
            if out and not out[-1][1]: out[-1] = (out[-1][0] + H[r[i]], False)
            else: out.append((H[r[i]], False))
            i += 1
    return out


def barras(L, k, titulo, tope_min, b0=0, b1=None):
    if b1 is None: b1 = len(L) // BLOQUE
    nb = b1 - b0
    v = [100.0 * sum(1 for x in L[BLOQUE * i:BLOQUE * (i + 1)] if x[1] == k) / BLOQUE for i in range(b0, b1)]
    top = max([tope_min] + v); top = 5 * (int(top) // 5 + 1)
    W, Hh, x0, y0 = 1040, 196, 36, 44; pw = W - x0 - 8; ph = Hh - y0 - 26; bw = pw / max(nb, 1)
    s = ['<svg viewBox="0 0 %d %d" role="img" aria-label="%s">' % (W, Hh, titulo)]
    for g in (0, top / 2, top):
        y = y0 + ph - ph * g / top
        s.append('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" class="gr"/><text x="%d" y="%.1f" class="ej" text-anchor="end">%g%%</text>' % (x0, W - 8, y, y, x0 - 6, y + 4, g))
    for i, p in enumerate(v):
        hh = ph * p / top; x = x0 + bw * i + 1
        s.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="2" class="%s"><title>lecturas %d a %d: %.0f %%</title></rect>' % (
            x, y0 + ph - hh, max(bw - 2, 1), max(hh, 0.5), "bn" if BLOQUE * (b0 + i) >= TEJE else "bv", BLOQUE * (b0 + i), BLOQUE * (b0 + i + 1) - 1, p))
    for j, (n, t) in enumerate(MARCAS):
        if b0 * BLOQUE <= n <= b1 * BLOQUE:
            x = x0 + bw * (n / BLOQUE - b0)
            s.append('<line x1="%.1f" x2="%.1f" y1="%d" y2="%d" class="mk"/><text x="%.1f" y="%d" class="ej" text-anchor="end">%s</text>' % (x, x, 4 + 12 * j, y0 + ph, x - 4, 12 + 12 * j, t))
    paso = 500 * max(1, math.ceil(nb * BLOQUE / 10 / 500))      # about ten numbers under the axis, whatever the width
    for n in range(-(-b0 * BLOQUE // paso) * paso, b1 * BLOQUE + 1, paso):
        s.append('<text x="%.1f" y="%d" class="ej" text-anchor="middle">%s</text>' % (x0 + bw * (n / BLOQUE - b0), Hh - 6, "{:,}".format(n).replace(",", ".")))
    s.append("</svg>"); return "".join(s)


ESTILO = "".join([
    ":root{--s:#fff;--t:#191919;--t2:#666;--g:#e4e4e4;--p:#f1f1f1;--bv:#b9c4d0;--bn:#1f5fa8;--ok:#1a7f4b;--no:#b3261e}",
    "@media(prefers-color-scheme:dark){:root{--s:#191919;--t:#efefef;--t2:#9c9c9c;--g:#333;--p:#262626;--bv:#4a5563;--bn:#7fb2ee;--ok:#5fd08f;--no:#ff8f80}}",
    "body{margin:24px;background:var(--s);color:var(--t);font:15px/1.45 system-ui,sans-serif;max-width:1080px}",
    "h1{font-size:20px;margin:0 0 4px}h2{font-size:15px;margin:26px 0 6px}.sub{color:var(--t2);margin:0 0 18px}",
    ".fichas{display:flex;gap:30px;flex-wrap:wrap;margin:0 0 6px}.ficha b{display:block;font-size:26px;font-weight:600}.ficha span{display:block;color:var(--t2);font-size:13px}.ficha .mini{font-size:12px}",
    "svg{width:100%;height:auto;display:block}.gr{stroke:var(--g);stroke-width:1}.mk{stroke:var(--t2);stroke-width:1;stroke-dasharray:3 3}.ej{fill:var(--t2);font-size:11px}",
    ".bv{fill:var(--bv)}.bn{fill:var(--bn)}rect:hover{opacity:.7}",
    ".ley{color:var(--t2);font-size:13px;margin:4px 0 0}.ley i{display:inline-block;width:10px;height:10px;border-radius:2px;margin:0 6px 0 14px;vertical-align:-1px}",
    "table{border-collapse:collapse;font-variant-numeric:tabular-nums;width:100%}td,th{padding:4px 14px 4px 0;text-align:left;border-bottom:1px solid var(--g);font-size:13px}th{color:var(--t2);font-weight:500}",
    "td.r{font-family:ui-monospace,Consolas,monospace;letter-spacing:.5px;color:var(--t2)}b.n{color:var(--t);background:var(--p);border-radius:3px;padding:0 2px}",
    ".viva{color:var(--ok)}.caida{color:var(--no)}.chip{display:inline-block;background:var(--p);border-radius:4px;padding:2px 8px;margin:0 6px 6px 0;font-family:ui-monospace,Consolas,monospace;font-size:13px}",
    ".pags a{margin-right:10px}",
    ".tabs{display:flex;gap:6px;margin:0 0 18px;border-bottom:1px solid var(--g)}.tabs a,.tabs b{padding:7px 14px;font-size:14px;text-decoration:none;color:var(--t2);border-bottom:2px solid transparent;margin-bottom:-1px}.tabs b{color:var(--t);border-bottom-color:var(--bn);font-weight:600}",
    ".med{display:grid;grid-template-columns:90px 1fr 60px;gap:10px;align-items:center;max-width:520px;font-size:13px;color:var(--t2);margin:6px 0}.med .via{position:relative;height:10px;background:var(--p);border-radius:5px}.med .via i{position:absolute;top:0;bottom:0;border-radius:5px}.med .via u{position:absolute;left:50%;top:-3px;bottom:-3px;width:1px;background:var(--t2)}"])


def pestanas(aqui):
    """The tabs every page of the lookout wears: what she weaves, and how she changes herself."""
    t = (("tejido.html", "Lo que teje"), ("mejoras.html", "Se mejora sola"), ("juego.html", "El juego"), ("aprende.html", "Cómo aprende"))
    return '<nav class="tabs">' + "".join("<b>%s</b>" % n if f == aqui else '<a href="%s">%s</a>' % (f, n) for f, n in t) + "</nav>"


def miles(n): return "{:,}".format(n).replace(",", ".")


def archivo(j): return os.path.join(os.path.dirname(OUT), "tejido-%d.html" % (j + 1))


def indice(viejas, aqui):
    if not viejas: return ""
    ls = ['<a href="tejido.html">las últimas</a>' if aqui is not None else "<b>las últimas</b>"]
    for j in reversed(range(viejas)):
        r = "%s–%s" % (miles(j * VENTANA * BLOQUE), miles((j + 1) * VENTANA * BLOQUE - 1))
        ls.append("<b>%s</b>" % r if j == aqui else '<a href="%s">%s</a>' % (os.path.basename(archivo(j)), r))
    return '<p class="ley pags">Más atrás, de a %s lecturas: %s</p>' % (miles(VENTANA * BLOQUE), " ".join(ls))


def pagina_vieja(L, j, viejas):
    b0, b1 = j * VENTANA, (j + 1) * VENTANA
    h = ['<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Vigía · lecturas %s a %s</title><style>' % (miles(b0 * BLOQUE), miles(b1 * BLOQUE - 1)),
         ESTILO, "</style></head><body>",
         "<h1>Lo que tejió Luma: lecturas %s a %s</h1>" % (miles(b0 * BLOQUE), miles(b1 * BLOQUE - 1)),
         '<p class="sub">Página fija: este tramo ya está completo y no cambia. <a href="tejido.html">Volver a lo de ahora</a></p>',
         "<h2>Lecturas que salieron en armonía, cada %d lecturas</h2>" % BLOQUE, barras(L, 1, "porcentaje de notas por bloque", 10, b0, b1),
         "<h2>Lecturas que convulsionaron, cada %d lecturas</h2>" % BLOQUE, barras(L, -1, "porcentaje de convulsiones por bloque", 5, b0, b1),
         indice(viejas, j), "</body></html>"]
    tmp = archivo(j) + ".tmp"; open(tmp, "w", encoding="utf-8").write("\n".join(h)); os.replace(tmp, archivo(j))


def ficha(n, t, sub=""): return '<div class="ficha"><b>%s</b><span>%s</span>%s</div>' % (n, t, '<span class="mini">%s</span>' % sub if sub else "")


def pagina(viva):
    L, cel, head, ver = leer(); n = len(L)
    nb_, sb_, en, es, ea, gc, gm, mn, mx, mq, mz = head
    D = L[TEJE:]; A = L[MARCAS[1][0]:TEJE]
    notas = [(TEJE + i, x) for i, x in enumerate(D) if x[1] == 1]
    pa = 100.0 * sum(1 for x in A if x[1] == 1) / max(len(A), 1)
    pd = 100.0 * len(notas) / max(len(D), 1)
    filas = []; desp = set(); todas = set(); tej = 0; cuenta = {}
    for ln, (r, k, de, d) in notas:
        c = cel.get(r); p = piezas(r, cel) if r else []; np_ = sum(1 for x in p if x[1])
        if r: todas.add(r)
        if c and c[2] > 0: desp.add(r)
        if np_ >= 2: tej += 1
        for t, es_n in p:
            if es_n: cuenta[t] = cuenta.get(t, 0) + 1
        filas.append((ln, "".join('<b class="n">%s</b>' % t if es_n else t for t, es_n in p), de, d,
                      "despierta" if c and c[2] > 0 else ("anotada, duerme" if c else "sin anotar"), np_))
    rescat = sum(1 for c in cel.values() if c[2] > 0 and c[1] > 0); recic = sum(1 for c in cel.values() if c[2] > 0 and c[1] < 0)
    estrellas = sorted(cuenta.items(), key=lambda x: -x[1])[:8]
    try: npal = os.path.getsize(lab("palabras")) // 16
    except OSError: npal = 0
    dijo = sum(1 for x in L if x[0] and PAL.search(tx(x[0])))
    nb = n // BLOQUE; b0 = max(0, nb - VENTANA); viejas = nb // VENTANA
    for j in range(viejas):
        if not os.path.exists(archivo(j)): pagina_vieja(L, j, viejas)
    h = ['<!doctype html><html lang="es"><head><meta charset="utf-8"><meta http-equiv="refresh" content="30"><title>Vigía · lo que teje Luma</title><style>',
         ESTILO, "</style></head><body>", pestanas("tejido.html"),
         "<h1>Lo que teje Luma</h1>",
         '<p class="sub">Actualizado %s · se renueva solo cada 30 s · Luma <span class="%s">%s</span> · %d lecturas registradas</p>' % (
             time.strftime("%H:%M:%S"), "viva" if viva else "caida", "● viva" if viva else "● no la veo corriendo", n),
         '<div class="fichas">',
         ficha(len(D), "lecturas desde que teje"),
         ficha("%d" % len(notas), "combinaron bien (%.1f %%)" % pd, "antes de tejer: %.1f %%" % pa),
         ficha("%d de %d" % (len(desp), len(todas)), "recetas anotadas ya despiertas"),
         ficha(tej, "hechas de dos notas o más"),
         ficha(sum(1 for x in D if x[1] == -1), "convulsionaron"),
         "</div>",
         '<div class="fichas">',
         ficha(npal, "palabras ascendidas", "%d lecturas dijeron alguna" % dijo),
         ficha(len(cel), "células de su juez"), ficha(rescat, "notas para tejer"), ficha(recic, "en el reciclador"),
         ficha("%d/4" % (gc & 255), "sinapsis de su juez", "%d veredictos" % ver),
         "</div>",
         "<h2>Lecturas que salieron en armonía, cada %d lecturas (las últimas %s)</h2>" % (BLOQUE, miles((nb - b0) * BLOQUE)), barras(L, 1, "porcentaje de notas por bloque", 10, b0, nb),
         '<p class="ley"><i style="background:var(--bv);margin-left:0"></i>antes de tejer<i style="background:var(--bn)"></i>tejiendo · pasá el mouse por una barra para ver el número</p>',
         "<h2>Lecturas que convulsionaron, cada %d lecturas</h2>" % BLOQUE, barras(L, -1, "porcentaje de convulsiones por bloque", 5, b0, nb),
         indice(viejas, None),
         "<h2>Engranajes que más aparecen dentro de las que combinan</h2><p>",
         "".join('<span class="chip">%s × %d</span>' % e for e in estrellas) or '<span class="sub">todavía ninguno</span>', "</p>",
         "<h2>Las últimas que combinaron bien</h2>",
         '<table><tr><th>lectura</th><th>receta (resaltado: notas de su juez)</th><th>armonía</th><th title="cuánto hablaron sus células en esa lectura contra el promedio de sus lecturas (su cuenta, en la cabeza del archivo de su juez); no es lo que paga">sorpresa</th><th>estado</th></tr>']
    for ln, rr, de, d, est, np_ in reversed(filas[-25:]):
        h.append('<tr><td>%d</td><td class="r">%s</td><td>%+d</td><td>%+d</td><td>%s</td></tr>' % (ln, rr, de, d, est))
    h.append("</table>")
    h.append('<p class="sub" style="margin-top:18px">Armonía: de +1 a +512 es nota (sus células hablaron sin taparse); bajo cero convulsiona. '
             '"Teje y anota" está marcado por su ritmo de lectura, no por reloj: el registro no guarda la hora. '
             'No se sabe qué brazo armó cada receta; se ve que combinó, no quién la tejió.</p></body></html>')
    tmp = OUT + ".tmp"; open(tmp, "w", encoding="utf-8").write("\n".join(h)); os.replace(tmp, OUT)


# HOW SHE CHANGES HERSELF (gen_leer.py: PW, her five moves): a second page, mejoras.html, made again only when what
# she keeps of it changed ("prefacio-lugar", "prefacio-no", "codigo-prueba", "codigo-mio"). It only reads.
MEJ = os.path.join(os.path.dirname(OUT), "mejoras.html")
JUGADAS = ("a su lectora", "a su cuerpo", "a su pensadora", "sacar una de su lectora", "a su propio código")
DONDE = ("puesta en su lectora", "puesta en la memoria de su cuerpo", "puesta en su pensadora", "sacada de su lectora: prueba vivir sin ella", "un cambio de su propio código: renació con él")


def q(n, k, size):
    """the first k words of a file of her house (zeros where it is shorter or missing)"""
    try: d = open(lab(n), "rb").read(size)
    except OSError: d = b""
    d += bytes(size - len(d)); return struct.unpack("<%dq" % k, d)


def aguja(nombre, S, Q):
    v = 0 if Q <= 0 else max(-100.0, min(100.0, 100.0 * S / (2 * Q ** 0.5)))
    if v >= 0: barra = '<i style="left:50%%;width:%.1f%%;background:var(--ok)"></i>' % (v / 2)
    else: barra = '<i style="right:50%%;width:%.1f%%;background:var(--no)"></i>' % (-v / 2)
    return '<div class="med"><span>%s</span><div class="via">%s<u></u></div><span>%+.0f %%</span></div>' % (nombre, barra, v)


def cambios(n):
    try: d = open(lab(n), "rb").read()
    except OSError: return []
    out = []
    for i in range(0, len(d) - 159, 160):
        r = struct.unpack_from("<20q", d, i); k = max(0, min(8, r[2]))
        out.append((r[1], " ".join("%08X" % x for x in r[3:3 + k]), " ".join("%08X" % x for x in r[11:11 + k])))
    return out


def pagina_mejoras(viva):
    st = q("prefacio", 15, 120); pw = q("prefacio-lugar", 30, 240)
    HS, HN, P, W, N, G, S1, Q1, S2, Q2 = pw[:10]; S4, N4, TN, LN = list(pw[16:20]) + [pw[27]], list(pw[20:24]) + [pw[28]], pw[24], pw[25]
    try: c = open(lab("prefacio-cuenta"), "rb").read()
    except OSError: c = b""
    marcas = {}
    for i in range(0, len(c) - 15, 16):
        v = struct.unpack_from("<q", c, i)[0]
        if v < 0: marcas[v] = marcas.get(v, 0) + 1
    try: no = open(lab("prefacio-no"), "rb").read()
    except OSError: no = b""
    sacadas = [struct.unpack_from("<5q", no, i) for i in range(0, len(no) - 39, 40)]
    mio, nomio = cambios("codigo-mio"), cambios("codigo-no")
    h = ['<!doctype html><html lang="es"><head><meta charset="utf-8"><meta http-equiv="refresh" content="15"><title>Vigía · Luma se mejora sola</title><style>',
         ESTILO, "</style></head><body>", pestanas("mejoras.html"),
         "<h1>Luma se mejora sola</h1>",
         '<p class="sub">%s · %s · se actualiza sola cuando ella cambia algo</p>' % (time.strftime("%d/%m %H:%M:%S"), '<b class="viva">está viva</b>' if viva else '<b class="caida">no está corriendo</b>'),
         '<div class="fichas">',
         ficha(sum(N4), "jugadas hechas"), ficha(sum(S4), "salieron bien"),
         ficha(LN - S4[3], "palabras en su lectora"), ficha(TN, "en su pensadora"), ficha(len(mio), "cambios de código suyos"),
         ficha(marcas.get(-1, 0), "anticuerpos"),
         ficha(("%+.0f" % (HS / HN)) if HN else "–", "armonía media de su vida"), "</div>"]
    h.append("<h2>Lo que está mirando ahora</h2>")
    if st[7] and W:
        h.append("<p><b>%s %s</b> · %s · %d lecturas con eso</p>" % ("El lugar" if P == 4 else "La palabra", miles(W), DONDE[P] if 0 <= P < 5 else "?", N))
        h.append(aguja("armonía", S1, Q1)); h.append(aguja("sorpresa", S2, Q2))
        h.append('<p class="ley">A la derecha se queda, a la izquierda sale. Decide cuando una aguja llega al borde (100 %); si una dice que hace daño, manda ésa.</p>')
    else:
        h.append('<p class="sub">Eligiendo su próxima jugada.</p>')
    h.append("<h2>Sus cinco jugadas</h2><table><tr><th>jugada</th><th>salieron bien</th><th>hizo</th><th>sus ganas</th></tr>")
    gan = [(2 * S4[i] + 1) / (2.0 * (N4[i] + 1)) for i in range(5)]; tot = sum(gan) or 1
    for i in range(5):
        h.append("<tr><td>%s</td><td>%d</td><td>%d</td><td>%.0f %%</td></tr>" % (JUGADAS[i], S4[i], N4[i], 100 * gan[i] / tot))
    h.append('</table><p class="ley">Sus ganas: cuánto elige cada jugada, según cómo le viene saliendo, más su suerte.</p>')
    h.append("<h2>Cambios de su propio código</h2>")
    if mio or nomio:
        # (what each one is, said by cambios_codigo.py at her last birth: the routine it fell in and the instructions
        #  by their names. Without that file, the instructions as her body keeps them)
        exp = {}
        try:
            for l in open(os.path.join(C, "..", "codigo-explicado.txt"), encoding="utf-8").read().split(chr(10)):
                f = l.split(chr(9))
                if len(f) == 5: exp[(f[0], f[1])] = f[2:]
        except OSError: pass
        h.append("<table><tr><th>lugar</th><th>en qué rutina</th><th>lo que había</th><th>lo que puso</th><th>estado</th></tr>")
        for lista, nombre, clase, dice in ((mio, "codigo-mio", "viva", "es suyo"), (nomio[-10:], "codigo-no", "caida", "no quedó")):
            for lugar, era, pone in reversed(lista):
                e = exp.get((str(lugar), nombre))
                rut, a, b = (e[0], e[1].replace(" ; ", "<br>"), e[2].replace(" ; ", "<br>")) if e else ("–", era, pone)
                h.append('<tr><td>%s</td><td class="r">%s</td><td class="r">%s</td><td class="r">%s</td><td class="%s">%s</td></tr>' % (miles(lugar), rut, a, b, clase, dice))
        h.append('</table><p class="ley">Qué hace cada uno, con lo de alrededor y el comentario de su rutina: documentacion/razar/automejora-bitacora.md (se escribe sola en cada nacimiento).</p>')
    else:
        h.append('<p class="sub">Todavía ninguno.</p>')
    h.append("<h2>Las últimas palabras que sacó</h2>")
    if sacadas:
        h.append("<table><tr><th>palabra</th><th>lecturas con ella</th><th>a favor</th></tr>")
        for w, n0, k0, n1, k1 in reversed(sacadas[-12:]):
            h.append("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % (miles(w), n1 if n1 >= 0 else "se durmió con ella", k1 if n1 >= 0 else "–"))
        h.append("</table>")
    else:
        h.append('<p class="sub">Todavía ninguna.</p>')
    h.append('<p class="sub" style="margin-top:18px">Cada jugada se juzga en vivo contra su vida entera, en armonía y en sorpresa. No hay grupo de control: '
             'alguna se queda o sale por suerte. Un cambio de código que la haga caer al nacer se deshace solo y su casa vuelve a como estaba.</p></body></html>')
    tmp = MEJ + ".tmp"; open(tmp, "w", encoding="utf-8").write(chr(10).join(h)); os.replace(tmp, MEJ)


# HER GAME WITH HER SCHOOL (gen_leer.py: GJ): a third page, juego.html, made again only when "juego" changed. It
# only reads "juego" (its state) and "juego-rondas" (sixteen bytes a round).
JUE = os.path.join(os.path.dirname(OUT), "juego.html")
ESCUELAS = ("su cubo, otra semilla", "su cubo disperso", "su cubo jerárquico", "su cubo circular", "su cubo modular", "su cubo caótico")
MODOS = {1: "cosas sin nombre", 2: "sus ocho formas", 3: "cosas que nunca practicó", 4: "señas que ve", 5: "preguntas"}


def tramo(rs):
    """a stretch of rounds -> (how many, right, best run, notes a melody)"""
    best = cur = 0
    for a, w in rs:
        cur = cur + 1 if (a >> 16) & 1 else 0; best = max(best, cur)
    n = len(rs); return n, sum((a >> 16) & 1 for a, w in rs), best, (sum((a >> 24) & 0xFFFF for a, w in rs) / n if n else 0)


def examen(rs, lleno):
    """Where her exam begins in a stage (the Capitan, 2026-12-11: "los aciertos esos son de aprendizaje, los
    verdaderos aciertos dan el 100%"). The exam is her run with no cuts: `lleno` right in a row, out of a first pass
    (a round of a pass begins the count again: in the pass her run is not counted). -> (where it begins or None,
    her run now). Before it, she is learning."""
    cur = 0
    for i, (a, w) in enumerate(rs):
        if (a >> 50) & 1 or not (a >> 16) & 1: cur = 0; continue
        cur += 1
        if cur >= lleno: return i - lleno + 1, cur
    return None, cur


def pasada(rs, lleno):
    """How far her first pass of this stage is: the hits of the pass she is in now. A stage begun again (she was born
    in the middle of it) has an older pass before: only the rounds after the last one that was not of a pass count."""
    if not rs or not (rs[-1][0] >> 50) & 1: return lleno if any((x[0] >> 50) & 1 for x in rs) else 0
    n = 0
    for x in reversed(rs):
        if not (x[0] >> 50) & 1: break
        n += (x[0] >> 16) & 1
    return min(lleno, n)


def pagina_juego(viva):
    try: b = open(lab("juego"), "rb").read()
    except OSError: b = b""
    b += bytes(192 - len(b)) if len(b) < 192 else b""; g = struct.unpack("<24q", b[:192])
    try: d = open(lab("juego-rondas"), "rb").read()
    except OSError: d = b""
    r = [struct.unpack_from("<2Q", d, i) for i in range(0, len(d) - 15, 16)]
    r = r[max(0, len(r) - g[2]):] if g[2] else []      # this game is the last rounds she counts herself: a game cut short leaves its own in the file
    K = max(1, g[1]); RK = K if g[0] == 5 else 4 * K      # (her run: one lap studying questions, four times K otherwise)
    KN = K                                                  # (test 5 with a grown repertoire: her pass goes through the new ones only)
    if g[0] == 5:
        try:
            km = struct.unpack("<q", open(lab("juego-memoria"), "rb").read()[:8])[0]
            if 0 < km < K and not g[10]: KN = K - km
        except (OSError, struct.error): pass
    pr = [x for x in r if not (x[0] >> 42) & 1]; te = [x for x in r if (x[0] >> 42) & 1]
    if g[0] == 5 and g[17] == 0:      # (test 5: a lot of new questions began after the last questions never practised)
        u = max([i for i, x in enumerate(r) if (x[0] >> 42) & 1] or [-1]); pr = [x for x in r[u + 1:] if not (x[0] >> 42) & 1]
    donde = "terminó" if g[10] else ("preguntándole las que nunca practicó" if g[0] == 5 and g[17] == 4 else None) or ("practicando en su cubo" if g[17] < 2 else ("pasando a otra escuela" if g[17] < 4 else "en " + ESCUELAS[min(5, (te[-1][0] >> 43) & 31)] if te else "en otra escuela"))
    n, ok, best, notas = tramo(r[-K:]) if r else (0, 0, 0, 0)
    h = ['<!doctype html><html lang="es"><head><meta charset="utf-8"><meta http-equiv="refresh" content="15"><title>Vigía · el juego de Luma</title><style>',
         ESTILO, "</style></head><body>", pestanas("juego.html"), "<h1>El juego de Luma con su escuela</h1>",
         '<p class="sub">%s · %s · %s</p>' % (time.strftime("%d/%m %H:%M:%S"), '<b class="viva">está viva</b>' if viva else '<b class="caida">no está corriendo</b>', donde),
         '<div class="fichas">', ficha(g[1], MODOS.get(g[0], "cosas")), ficha(g[12] or "5", "lado de su cubo"), ficha(miles(g[2]), "rondas jugadas"),
         ficha(min(4 * KN, pasada(pr if g[0] == 5 else [y for y in te if (y[0] >> 43) & 31 == (te[-1][0] >> 43) & 31] if te else pr, 4 * KN)), "primera pasada", "de %d, sin retroceder" % (4 * KN)), ficha(g[6], "racha sin cortes", "necesita %d" % RK), ficha("%d %%" % (100 * ok // n) if n else "–", "aciertos, última vuelta"),
         ficha(miles(int(notas)), "notas por melodía"), ficha(g[7] or "–", "ronda en que llegó")]
    if g[0] == 5:      # (test 5: the questions she never practised, asked in her same school without learning)
        h.append(ficha("%d de %d" % (g[19], g[18]) if g[18] else "–", "nunca vistas, acertadas", "de %d; el azar da 1 de %d" % (g[22], K)))
    h.append("</div>")
    h.append("<h2>Por dónde va</h2><table><tr><th>etapa</th><th>rondas</th><th>aprendiendo</th><th>examen</th><th>notas por melodía</th><th>tiempo</th><th></th></tr>")
    etapas = [("aprendiendo en su cubo", pr)] + [(ESCUELAS[i], [x for x in te if (x[0] >> 43) & 31 == i]) for i in range(6)]
    if g[0] == 5:      # (test 5: the questions never practised are asked once each life, apart; a round alone is a line of his)
        etapas = [("aprendiendo en su cubo", pr)]
        vez, run = [], []
        for x in r + [(0, 0)]:
            if x[1] and (x[0] >> 42) & 1: run.append(x); continue
            if run: vez.append(run); run = []
        P = max(1, g[22]); nv = [v[:P] for v in vez if len(v) > 1]; ch = sum(len(v) - P if len(v) > 1 else 1 for v in vez if len(v) != P)
        g5 = ['<h2>Preguntas que nunca practicó, vez por vez</h2><table><tr><th>vez</th><th>acertadas</th><th></th></tr>']
        for i, v in enumerate(nv, 1):
            ok = sum((a >> 16) & 1 for a, w in v)
            g5.append("<tr><td>%d</td><td>%d de %d (%d %%)</td><td>%s</td></tr>" % (i, ok, len(v), 100 * ok // len(v), "la de ahora" if i == len(nv) else ""))
        g5.append("</table><p class=\"sub\">Cada vez que nace, se le preguntan sin dejarla aprender; el azar da 1 de %d. Charlas tuyas contestadas por su cubo: %d.</p>" % (K, ch))
    # How long each stage takes (the Capitan, 2026-12-11: "toma los tiempos que se demora en los desafios"). Her rounds
    # keep no hour, so the clock is here: when a stage's rounds were first seen and when they last grew. Kept beside
    # this page; a game with fewer rounds than the one kept is another game.
    tp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "juego-tiempos.json")
    try: T = json.load(open(tp, encoding="utf-8"))
    except (OSError, ValueError): T = {}
    if T.get("rondas", 0) > g[2]: T = {}
    ahora = time.time(); cambio = T.get("rondas") != g[2]; T["rondas"] = g[2]
    for i, (nombre, rs) in enumerate(etapas):
        if not rs: continue
        e = T.setdefault(str(i), {"desde": ahora, "hasta": ahora, "n": len(rs)})
        if e["n"] != len(rs): e["n"] = len(rs); e["hasta"] = ahora
    if cambio:
        try: json.dump(T, open(tp, "w", encoding="utf-8"))
        except OSError: pass
    for i, (nombre, rs) in enumerate(etapas):
        if not rs: continue
        n, ok, best, notas = tramo(rs); ini, cur = examen(rs, RK)
        est = '<span class="viva">llegó</span>' if ini is not None else ""
        ap = rs[:ini] if ini is not None else rs; an, aok = len(ap), sum((a >> 16) & 1 for a, w in ap)
        apr = "%s rondas, %d %%" % (miles(an), 100 * aok // an) if an else "–"
        if ini is not None: exa = '<b class="viva">%d de %d (100 %%)</b>' % (RK, RK)
        elif rs and (rs[-1][0] >> 50) & 1: exa = "en la primera pasada"
        else: exa = "en racha: %d de %d" % (cur, RK)
        e = T.get(str(i)); seg = int(e["hasta"] - e["desde"]) if e and not e.get("sin") else -1
        dur = ("%d h %02d min" % (seg // 3600, seg % 3600 // 60) if seg >= 3600 else "%d min %02d s" % (seg // 60, seg % 60)) if seg >= 0 else "–"
        h.append("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (nombre, miles(n), apr, exa, miles(int(notas)), dur, est))
    h.append("</table>")
    # one chart for each school: a bar each K rounds, learning in grey, her exam in green
    if r:
        B = max(K, 1)
        h.append("<h2>Aciertos por vuelta, escuela por escuela (cada barra son %d rondas)</h2>" % B)
        for nombre, rs in etapas:
            if not rs: continue
            ini, cur = examen(rs, RK); corte = ini if ini is not None else len(rs)
            bl = [("bv", rs[i:min(i + B, corte)]) for i in range(0, corte, B)] + [("ok", rs[i:i + B]) for i in range(corte, len(rs), B)]
            na = sum(1 for c, x in bl if c == "bv")
            h.append('<p style="margin:16px 0 4px;font-size:13px"><b>%s</b> <span style="color:var(--t2)">· %d %s aprendiendo%s</span></p>'
                     % (nombre, na, "vuelta" if na == 1 else "vueltas", " · examen %d de %d" % (RK, RK) if ini is not None else ""))
            h.append('<div style="display:flex;align-items:flex-end;gap:2px;height:64px;border-bottom:1px solid var(--g)">')
            for c, x in bl:
                p = 100 * sum((a >> 16) & 1 for a, w in x) // len(x)
                h.append('<div title="%s: %d de %d (%d %%)" style="flex:1;max-width:28px;height:%d%%;min-height:1px;background:var(--%s);border-radius:2px 2px 0 0"></div>'
                         % ("examen" if c == "ok" else "aprendiendo", sum((a >> 16) & 1 for a, w in x), len(x), p, p, c))
            h.append("</div>")
        if g[0] == 5: h += g5
        h.append('<p class="ley"><i style="background:var(--bv);margin-left:0"></i>aprendiendo<i style="background:var(--ok)"></i>examen: la racha sin cortes · pasá el mouse por una barra para ver el número</p>')
    h.append('<p class="sub" style="margin-top:18px">Aprendiendo: la primera pasada, donde falla y repara, y los intentos de racha que se cortaron. Examen: '
             'cada cosa cuatro veces seguidas, al azar, sin un solo error; cuando llega, es el cien por ciento.</p></body></html>')
    if g[0] == 5: h = pagina_preguntas(g, r, viva)      # (her questions: lot by lot, see pagina_preguntas)
    tmp = JUE + ".tmp"; open(tmp, "w", encoding="utf-8").write(chr(10).join(h)); os.replace(tmp, JUE)


# HOW SHE LEARNS (the Capitan, 2026-12-12, while she was being taught with his own sentences: "anda mostrandome como
# aprende en el vigia, no quiero quedarme ciego justo cuando aprende"). Her "dialogo" keeps what he says and not what
# she answers; her answer is in "respuesta". Each time that file changes, a line is kept beside this file
# (aprende.json): when, his last sentence, her answer, and her school as "escuela" has it (the doll open, the answers
# judged and paid in her life). Nothing is looked at on a timer of its own: only when she answered.
APR = os.path.join(os.path.dirname(OUT), "aprende.html"); APJ = os.path.join(os.path.dirname(OUT), "aprende.json")


_vos_visto = [None]


def anota_respuesta():
    """only her FIRST answer after a new line of his: "respuesta" also holds what she thinks while she studies alone
    (her books read aloud), every few seconds, and that is not an answer to him (seen 2026-12-12: sixty lines in an
    hour after one question of his)"""
    try: hist = json.load(open(APJ, encoding="utf-8"))
    except (OSError, ValueError): hist = []
    try:
        d = open(lab("dialogo"), "rb").read().decode("utf-8", "replace").splitlines()
        nv = sum(1 for l in d if l.startswith("vos:"))
        if _vos_visto[0] is None or nv == _vos_visto[0]:
            _vos_visto[0] = nv; return hist
        _vos_visto[0] = nv
        vos = next((l[4:].strip() for l in reversed(d) if l.startswith("vos:")), "")
        resp = open(lab("respuesta"), "rb").read().decode("utf-8", "replace").strip()
        e = struct.unpack("<7q", (open(lab("escuela"), "rb").read() + bytes(56))[:56])
    except OSError: return hist
    hist.append({"t": time.strftime("%d/%m %H:%M:%S"), "vos": vos, "luma": resp, "abierta": e[0], "juzgadas": e[4], "pagadas": e[3]})
    tmp = APJ + ".tmp"; json.dump(hist, open(tmp, "w", encoding="utf-8"), ensure_ascii=False); os.replace(tmp, APJ)
    return hist


def linea(vals, color, alto, ancho, tope):
    if len(vals) < 2: return ""
    pts = " ".join("%.1f,%.1f" % (ancho * i / (len(vals) - 1), alto - alto * v / tope) for i, v in enumerate(vals))
    return '<polyline fill="none" stroke="%s" stroke-width="2" points="%s"/>' % (color, pts)


def pagina_aprende(viva, hist):
    import html as _h
    u = hist[-1] if hist else {"abierta": 0, "juzgadas": 0, "pagadas": 0}
    paga = [100.0 * x["pagadas"] / x["juzgadas"] if x["juzgadas"] else 0 for x in hist]
    lado = [x["abierta"] for x in hist]
    W, A = 900, 160
    h = ['<!doctype html><html lang="es"><head><meta charset="utf-8"><meta http-equiv="refresh" content="10"><title>Vigía · cómo aprende Luma</title><style>',
         ESTILO, "</style></head><body>", pestanas("aprende.html"), "<h1>Cómo aprende Luma charlando</h1>",
         '<p class="sub">%s · %s · su escuela es un cubo de 100 y abre una muñeca más cuando sus respuestas pagan claramente menos que su vida</p>'
         % (time.strftime("%d/%m %H:%M:%S"), '<b class="viva">está viva</b>' if viva else '<b class="caida">no está corriendo</b>'),
         '<div class="fichas">', ficha(len(hist), "respuestas vistas"), ficha(u["abierta"], "lado abierto de su cubo", "de 100"),
         ficha(miles(u["juzgadas"]), "respuestas juzgadas"), ficha(miles(u["pagadas"]), "le pagaron"),
         ficha("%.0f %%" % (paga[-1] if paga else 0), "le pagan"), "</div>"]
    if len(hist) > 1:
        h.append('<h2>Su escuela, respuesta por respuesta</h2><svg viewBox="0 0 %d %d" style="width:100%%;max-width:%dpx;background:#0b1720;border-radius:8px">' % (W, A + 10, W)
                 + linea(paga, "#4cc38a", A, W, 100) + linea(lado, "#e0b040", A, W, max(10, max(lado) + 2)) + "</svg>"
                 '<p class="sub"><span style="color:#4cc38a">verde</span>: qué parte de sus respuestas le pagan · <span style="color:#e0b040">dorado</span>: el lado abierto de su cubo</p>')
    h.append("<h2>Lo último que charlaron</h2><table><tr><th>hora</th><th>vos</th><th>Luma</th><th>lado</th><th>le pagan</th></tr>")
    for x, pg in list(zip(hist, paga))[::-1][:40]:
        h.append("<tr><td>%s</td><td>%s</td><td><b>%s</b></td><td>%d</td><td>%.0f %%</td></tr>" % (x["t"], _h.escape(x["vos"]), _h.escape(x["luma"]), x["abierta"], pg))
    h.append("</table></body></html>")
    tmp = APR + ".tmp"; open(tmp, "w", encoding="utf-8").write(chr(10).join(h)); os.replace(tmp, APR)


def pagina_preguntas(g, r, viva):
    """HER QUESTIONS, LOT BY LOT (the Capitan, 2026-12-12: "para mi que el vigia me muestra todo mal"). The page of the
    schools added up all her lots. Here each lot is what she studied between two of her checks (the questions she never
    practised, asked in a row without learning), and its check. A single asked round alone is a line of his."""
    P = max(1, g[22]); lotes, cur, ctl = [], [], []
    for x in r + [(0, 0)]:
        if x[1] and (x[0] >> 42) & 1: ctl.append(x); continue
        if len(ctl) > 1:
            lotes.append((cur, ctl[:P])); cur = []
        ctl = []
        if x[1]: cur.append(x)
    pc = lambda v: 100 * sum((a >> 16) & 1 for a, w in v) // len(v) if v else 0
    lista = g[10] and g[17] == 4 and g[22] and g[18] >= g[22]     # (ready in THIS life: her check was done; she clears it at birth)
    estado = "terminó: lista para charlar" if lista else ("estudiando lo nuevo" if g[17] == 0 else "naciendo: haciendo su control, todavía no le escribas")
    ult = lotes[-1] if lotes else ([], [])
    h = ['<!doctype html><html lang="es"><head><meta charset="utf-8"><meta http-equiv="refresh" content="10"><title>Vigía · el juego de Luma</title><style>',
         ESTILO, "</style></head><body>", pestanas("juego.html"), "<h1>Luma estudia preguntas, lote por lote</h1>",
         '<p class="sub">%s · %s · %s</p>' % (time.strftime("%d/%m %H:%M:%S"), '<b class="viva">está viva</b>' if viva else '<b class="caida">no está corriendo</b>', estado),
         '<div class="fichas">', ficha(g[1], "preguntas que sabe"), ficha((g[1] - 30) // 16, "lote", "terminado" if g[10] else "estudiándolo"),
         ficha(len(cur), "rondas del lote de ahora"), ficha("%d %%" % pc(cur[-max(1, g[1] - (lotes and 0 or 0)):]) if cur else "–", "aciertos en este lote"),
         ficha("%d de %d" % (sum((a >> 16) & 1 for a, w in ult[1]), len(ult[1])) if ult[1] else "–", "control del último lote", "el azar da 1 de %d" % max(1, g[1])), "</div>",
         "<h2>Lote por lote</h2><table><tr><th>lote</th><th>rondas de estudio</th><th>acertó estudiando</th><th>control (nunca vistas)</th></tr>"]
    n_ult = (g[1] - 30) // 16 if g[10] else (g[1] - 30) // 16 - 1     # (her lots: 30 questions, then 16 each)
    for i, (est, c) in enumerate(lotes):
        h.append("<tr><td>%d</td><td>%d</td><td>%d %%</td><td>%d de %d</td></tr>" % (n_ult - (len(lotes) - 1 - i), len(est), pc(est), sum((a >> 16) & 1 for a, w in c), len(c)))
    if not g[10] and cur:
        h.append('<tr><td>%d (ahora)</td><td>%d</td><td>%d %%</td><td>–</td></tr>' % ((g[1] - 30) // 16, len(cur), pc(cur)))
    h.append('</table><p class="sub" style="margin-top:18px">Cada lote estudia sólo sus preguntas nuevas, hasta una vuelta '
             'sin errar; después se le preguntan las 16 que nunca practicó, sin dejarla aprender. Lo que ya sabía no se repasa.</p></body></html>')
    return h


def viva_ahora():
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        "(Get-CimInstance Win32_Process -Filter \"Name='janaxos.exe'\" | Where-Object { $_.ExecutablePath -like '%s\\*' -or $_.CommandLine -like '*%s/*' } | Measure-Object).Count" % (BIN, BIN.replace(chr(92), "/"))],
                       capture_output=True, text=True).stdout.strip()
    return r != "0"


P = lab("armonia"); visto = None; t0 = time.time(); t_viva = 0; viva = True; caida = 0
visto_r = None
try: visto_r = os.path.getmtime(lab("respuesta"))   # (what she said before the lookout came: not a new answer)
except OSError: pass
try: _h0 = json.load(open(APJ, encoding="utf-8"))
except (OSError, ValueError): _h0 = []
try: pagina_aprende(True, _h0)        # (the page is there from the start, empty until she answers)
except Exception as e: print("aprende:", repr(e), flush=True)
PM = [lab(x) for x in ("prefacio-lugar", "prefacio-no", "codigo-prueba", "codigo-mio", "codigo-no")]; visto_m = None; visto_j = None
YO = os.path.abspath(__file__); yo_m = os.path.getmtime(YO)
while True:
    # (HIS LOOKOUT IS ALWAYS THE ONE THAT IS WRITTEN (the Capitan, 2026-12-12: "que ya no pase ese error, se viene
    #  repitiendo hace rato"): mended, the old one went on running and showed the old numbers until somebody started it
    #  again. When this file changes, it starts itself again, the same way: a stat a look, nothing more)
    try:
        if os.path.getmtime(YO) != yo_m:
            print("vigia: mi archivo cambio, arranco de nuevo", flush=True); os.execv(sys.executable, [sys.executable] + sys.argv)
    except OSError: pass
    if time.time() - t_viva > (600 if viva else 30):      # (not running: looked at again soon, she may be being born)
        t_viva = time.time(); viva = viva_ahora(); caida = 0 if viva else caida + 1; visto = None
        if caida >= 2:
            pagina(False); print("LUMA no esta corriendo (dos miradas seguidas, 10 min aparte)", flush=True); sys.exit(1)
    try: m = os.path.getmtime(P)
    except OSError: m = None
    if m is not None and m != visto:
        visto = m
        try: pagina(viva)
        except Exception as e: print("pagina:", repr(e), flush=True)
    mm = tuple(os.path.getmtime(x) if os.path.exists(x) else 0 for x in PM) + (viva,)
    if mm != visto_m:
        visto_m = mm
        try: pagina_mejoras(viva)
        except Exception as e: print("mejoras:", repr(e), flush=True)
    try: mj = os.path.getmtime(lab("juego"))
    except OSError: mj = 0
    if (mj, viva) != visto_j:
        visto_j = (mj, viva)
        try: pagina_juego(viva)
        except Exception as e: print("juego:", repr(e), flush=True)
    try: mr = os.path.getmtime(lab("respuesta"))
    except OSError: mr = None
    if mr is not None and mr != visto_r:
        visto_r = mr
        try: pagina_aprende(viva, anota_respuesta())
        except Exception as e: print("aprende:", repr(e), flush=True)
    if len(sys.argv) > 2: print("una pasada, escrita", OUT); sys.exit(0)
    if time.time() - t0 > HORAS * 3600:
        print("vigia: termino solo a las %.1f horas" % HORAS, flush=True); sys.exit(0)
    # (2 s: while he teaches her she answers every 3 or 4 s, and each answer must be seen; looking whether a file
    #  changed costs a stat, near nothing. Criterion, not measured)
    time.sleep(2)
