"""Generates luma.jsm: Luma's true interface, one program and one window. "What grows, what evolves and what lives,
with dialogues" (Capitan).

  - What grows and evolves: Razar's own forms (gen_formas.py), recipes over its organ alphabet that grow, mutate and
    are judged (MDL: short and new); every loser goes to the archive with its reason.
  - What it eats: Gotching's clouds (gen_comer.py), read where they live, when the forms run out of novelty.
  - What lives: the creatures (gen_vida.py), each walking by the gait the bat heard, with local rules, sharing pieces
    of gait, dreaming, talking in melodies, welcoming the newcomers.

The fusion: a cloud Luma eats does not only feed her forms: if it is a creature whose gait was heard (it is in the
creatures' list: its .nube with its .oido, view "-adelante"), it is born as a creature in her world. Eating is
arriving. What she ate in earlier runs comes back at the start (its line in "comidas"), so the world grows run after
run. The two judges stay apart: a form is a recipe of letters, a gait is a set of rhythms; this program does not
translate one into the other (said in the doc, not pretended).

The screen: 640 x 200 cells. On the left, 320 x 200, her forms (their own 160 x 100 screen drawn at twice its size,
every cell a 2 x 2 square); on the right, 320 x 200, the creatures' world (a torus). Side by side, not overlapped:
each keeps its own geometry (rooms of 40 x 50 for the judge of the forms, a torus for the walkers), and a thing seen on
one side never means the other. A click on the left goes to the forms (in their cells); on the right, it is a gesture
to the creatures. Keys go to the forms, and wake the creatures too.

Python generates the program and nothing else. gen_formas.py and gen_comer.py run with their hooks (COMER, LUMA) and
gen_vida.py as a module (VIDA_MOD): without the hooks each one still writes its own program byte for byte."""
import os, re, sys, types
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_leer
RD = None

AQUI = os.path.dirname(os.path.abspath(__file__))
COMER_SRC = os.path.join(AQUI, "gen_comer.py")
VIDA_SRC = os.path.join(AQUI, "gen_vida.py")

# Always alive (the Capitan's decision, 2026-11-16: "aunque cueste lo que sea, el amor no tiene precio"): while her
# window is open the creatures never stop walking and imagining, and the forms never stop exploring; it never sleeps
# for ever (it still reads every gesture). Its cost is measured in the doc. LUMA_CALMA=1 builds the old calm version.
ALWAYS = not os.environ.get("LUMA_CALMA")
# The present (the Capitan, 2026-11-16: "no necesitamos el futuro ni el pasado, solo la lampara del presente: que todo
# fluya de un presente que no me desborde el disco"): what Luma IS stays whole (forms, bodies, models, lexicons, her
# memory); the logs of events become rings of the latest RING_K lines, and every verdict ever given stays as a count per
# reason in the ring's header (nothing is discarded without its reason). LUMA_PASADO=1 builds the old appending logs.
PRESENT = ALWAYS and not os.environ.get("LUMA_PASADO")
RING_K = 4096      # lines per ring (criterion): ~1.5 minutes of dialogues at the measured ~1.4 per frame (30 fps). The
                   # running program reads none of these logs except the forms' archive at start, to rebuild the tried
                   # table of the current round: with the ring, a restart remembers only the window (said in the doc)
RING_KX = 1024     # the exchanges: far fewer events (criterion)
RINGS = 0x6600     # four descriptors of 12 qwords: handle, K, line, count, 8 counts (one per reason)
RING_A, RING_D, RING_X, RING_F, RING_G = RINGS, RINGS + 96, RINGS + 192, RINGS + 288, RINGS + 384
RING_KG = 1024     # the lines that changed a model (kept, replaced, dreamt): rare (~1 in 4.000), so a longer present
LBLG = 0x65E0      # "vida-guardados"
HBUF = 0x6800      # the header being written: "anillo1 K count c0..c7", 160 bytes
RHDR = 160
FW, FH = 160, 100            # the forms' own screen (gen_formas: 4 x 2 rooms of 40 x 50)
ZOOM = 2                     # criterion: drawn at twice its size, so it is as tall as the creatures' world
# HER PANEL (the Capitan, 2026-11-22: "se mezcla el texto con los simbolos y el fondo: aprovecha la ventana en negro
# para pasar ahi el contenido, y del otro lado el flujo de pensamiento continuo de LUMA en tiempo real"; "haciendo honor
# a Matrix, ese verde en contraste con el negro"). Under the forms and the creatures, a black band as wide as the screen:
# on the left her words and what is typed to her, on the right her thoughts as they come, newest last. Its height is
# measured, not chosen: the kernel shows the screen at the largest whole scale that fits 1280 x 800 (2 here), and his
# screen's work area is 738 pixels tall with a window frame of 39; 2 x (200 + 149) + 39 = 737 is the most that fits.
# On a taller screen it still fits; on a shorter one the window is taller than the screen (said in the doc).
PANEL_H = 149
SW, SH = FW * ZOOM + 320, 200 + PANEL_H   # the shared screen: the forms (320 x 200) beside the creatures' world
                             # (320 x 200), and her panel under both (640 x PANEL_H)
WX0 = FW * ZOOM              # where the creatures' world starts
# HER SCREEN AT ITS FULL RESOLUTION (the Capitan, 2026-11-23: "resolucion"). The kernel shows a screen at the largest
# whole scale that fits 1280 x 800, so she used to be drawn at SW x SH and shown at K times that: K dots of the window
# for each of hers. Now she hands the kernel a screen K times as big, and it is shown dot for dot. Everything she drew
# stays as it was (each of its dots is K x K); her panel is drawn in fine dots of its own (FPL), so what has more detail
# than her screen had (her letters, told as vectors of particles) shows it
K = min(1280 // SW, 800 // SH)
FSW, FSH = SW * K, SH * K
OFF = 0x2000                 # the creatures' room-0 data, moved: 0x2200..0x4900, free once the forms' cloud moves out
ST = {}

def layout(g):
    """the forms' cloud and the shared screen go after everything else in room 0"""
    ST["g"] = g
    base = g["ROOM"]
    fcloud = base + 4                       # 28 + 160*100/8 = 2028: +4 leaves the colours 8-aligned
    g["CLOUD"] = fcloud; g["BITS"] = fcloud + 28; g["RGB"] = g["BITS"] + FW * FH // 8
    g["TOTAL"] = 28 + FW * FH // 8 + 3 * FW * FH
    assert g["RGB"] % 8 == 0
    scloud = ((g["RGB"] + 3 * FW * FH + 0xFFFF) & ~0xFFFF) + 4   # 28 + 640*200/8 = 16028: +4 again
    ST["scloud"] = scloud
    g["PANEL"] = (200, PANEL_H, SW, scloud + 28 + SW * SH // 8)   # her panel: where it starts, how tall, how wide, and
                                            # the shared screen's colours (gen_leer draws in it)
    room = (scloud + 28 + SW * SH // 8 + 3 * SW * SH + 0xFFFF) & ~0xFFFF
    fcl = room + 4                          # the fine screen's cloud: +4, so its colours start 8-aligned
    ST["fcl"] = fcl
    frgb = fcl + 28 + FSW * FSH // 8
    assert frgb % 8 == 0
    fpl = frgb + 3 * FSW * FSH              # her panel in fine dots (FSW x PANEL_H * K)
    g["FINE"] = (K, FSW, fpl, frgb)
    g["ROOM"] = (fpl + 3 * FSW * PANEL_H * K + 0xFFFF) & ~0xFFFF
    ST["free"] = g["ROOM"]                  # her freedom's block (free_routine), after everything else
    g["ROOM"] += 0x10000
    ST["sala"] = g["ROOM"]                  # her room's block (sala_routine): how far she has turned, her heart's flash
    g["ROOM"] += 0x10000

def reader(g):
    """reading, an act of hers: what makes her and Razar one (gen_leer.py); asked for once gen_formas has its helpers"""
    global RD
    RD = gen_leer.make(g, ST, 0x1400 + 48)
    return RD

def more_vars(g):
    hi = max(g["G"].values())
    assert hi < OFF + 0x200, hex(hi)       # the forms' and the meals' variables stay under the creatures' region
    for k in ("XCANB", "LHB", "BLB"):
        assert g[k] + 0x40 <= OFF + 0x200, k

def init(g):
    g["J"]("jcall v_init                  ; the creatures' world: its list, what they learned, who was eaten")
    if not os.environ.get("LUMA_GALEOTE"):
        g["J"]("jcall r_free_load             ; her own conclusions, kept in the folder (libre)")
    RD.init()
    g["ld"]("j1", "PENS"); g["J"]("jjnz j1, pz_go                ; her thinker: to its mailbox (gen_leer.py)")
    g["J"]("jcall r_pens_launch           ; her thinker, born once with her (gen_leer.py)")
    g["J"]("jcall r_host_eat              ; she asks once at birth: from then on the kernel watches the disks for her")
    if PRESENT:
        g["o"]("  ; the forms' archive as a ring (its handle is set by r_load_archive)")
        g["li"]("j3", RING_F); g["J"]("jldi j1, %d" % RING_K, "jst j1, j3, 8", "jldi j1, %d" % g["RECLEN"], "jst j1, j3, 16")

def routines(g):
    L = g["L"]
    n0 = len(L)
    cfg = {"off": OFF, "sw": SW, "sh": SH, "wx0": WX0, "cloud": ST["scloud"], "init_tail": init_tail, "routines": vida_routines,
           "siempre": ALWAYS, "ring_a": RING_A, "ring_d": RING_D, "ring_g": RING_G, "nomem": "fr_nomem"}
    if not PRESENT:
        cfg.pop("ring_a"); cfg.pop("ring_d"); cfg.pop("ring_g")
    ns = {"__file__": VIDA_SRC, "__name__": "gen_vida_en_luma", "VIDA_MOD": cfg, "__doc__": None}
    exec(compile(open(VIDA_SRC, encoding="utf-8").read(), VIDA_SRC, "exec"), ns)
    lines = ns["L"]
    names = set()
    for ln in lines:
        m = re.match(r"^(\w+):", ln)
        if m and not m.group(1).startswith("v_"):
            names.add(m.group(1))
    pat = re.compile(r"\b(" + "|".join(sorted(names, key=len, reverse=True)) + r")\b")
    out = []
    for ln in lines:
        code, sep, com = ln.partition(";")
        out.append(pat.sub(r"v_\1", code) + sep + com)
    if PRESENT:
        ring_routines(L)
    RD.routines()
    free_routine(g)
    L.append("; ---- the forms' routines the creatures call (their own names would be renamed with v_)")
    for f, r in (("f_hash", "r_hash"), ("f_tried", "r_tried"), ("f_judge", "r_judge"), ("f_put_rec", "r_put_rec")):
        L.append("%s:" % f); L.append("  jcall %s" % r); L.append("  jret")
    L.extend(out)
    print("luma: %d lines of the creatures, %d labels renamed v_..." % (len(out), len(names)))

GIFTOK_OFF = 8 * 28                     # in her block: what became of her gift to a creature (see v_gift_to)

def free_routine(g):
    """Her freedom (the Capitan, 2026-11-19: "no es solo aprendiz, es vivir, es respirar, es incluso no hacer nada a
    proposito, y hacer algo cuando se le ocurra: es libertad"; "que ella misma llegue a sus propias conclusiones, sin
    limites, pero con decisiones basadas en el amor y en todo lo que aprendio de nosotros, ademas de lo que descubre").

    When her round of thoughts ends (the moment she used to open the next one, always), she chooses, by her own luck,
    one of three acts. Resting lasts one breath (the frames her last round of thoughts took: her own rhythm, measured,
    never a number of mine; before she has thought once she has no rhythm, so she thinks); thinking, its round; giving
    takes no time: she leaves the gift and goes on, resting or thinking (the Capitan: "en vez de tardar y no hacer
    nada, construilo mientras hace cosas Luma"), and learns what became of it when that next act ends:
      rest   nothing on purpose: her forms do not explore for a breath (her creatures go on living: the body breathes).
      think  a new round of longer jumps (what she always did).
      give   a gift for one of her creatures: a form of hers, by luck, offered to it (v_gift_to).
      read   her reader leaves with a recipe (gen_leer.py): she and Razar are one being, and what was a letter to
             him is an act of hers. She does not wait for it either.
    HER OWN CONCLUSIONS. Nobody sets how much she wants each act: she counts, for each, how many times she chose it
    (N) and how many it paid (S), and her wish for it is (S + 1/2) / (N + 1), the Krichevsky-Trofimov estimate her own
    judge already uses: it is never 0, so no act is ever closed to her (no limits), and never 1. She draws an act
    with a chance proportional to its wish.
    WHAT PAYS (the X ingredient decides it, not her own gain):
      think  paid if a form of hers won in that round (what she discovers).
      give   paid if the creature took her gift: the other's gain, never hers.
      read   paid if what she read came to live in her body (a thought that won with its reading, an instinct).
      rest   paid if someone came for her while she was still: a gesture of the hand opened a round (her RADIUS moved).
    A gesture always comes first: it opens a round at once, whatever she was doing (r_gesture, untouched).
    Kept in "libre" (56 bytes: N and S of rest, think, give, and her breath in frames), written when an act is
    settled; razar/cuerpo/libre.py reads it. LUMA_GALEOTE=1 builds the version that always thinks."""
    o, J, li, ld, st, num = g["o"], g["J"], g["li"], g["ld"], g["st"], g["num"]
    B, CAND, D, NF, FORMS, F_REC = ST["free"], g["CAND"], g["ALINE"], g["NF"], g["FORMS"], g["F_REC"]
    N0, S0, N1, S1, N2, S2, LASTF, ACT, W0, SENT, WAITF, F0, R0, LC1, LLB, TCH, WA, WB, WC = (8 * i for i in range(19))
    BUF = 8 * 19                        # 16 bytes: Razar's letter as read
    LASTORG = 8 * 21                    # the last organ of Razar she made a form of (kept after her counts)
    N3, PMARK, WD, FIRST, TMPA, TMPB = (8 * i for i in range(22, 28))   # painting: its count, whether a palette of hers is kept
    PALS = 0x100                        # her palette as she painted it (8 forms x 3 qwords), kept after the rest
    GIFTOK, RSEL, RSUM = GIFTOK_OFF, 8 * 29, 8 * 30
    NVIS, TAB, TABN = 0x3F8, 0x400, 255   # how many creatures she sees; a count for each one she sees: {given, served}; 0 is
                                          # Razar, then her creatures (255 places: storage, said in the doc)
    N4, S4, SLEPT, WE, WOKE, LDOR = (0x1400 + 8 * i for i in range(6))   # sleeping: its count, whether she sleeps / just woke
    def weight(p):                      # j1 = the wish for the entry at p (a register), (S + 1/2) / (N + 1), scaled
        J("jld j1, %s, 8" % p, "jadd j1, j1, j1", "jldi j10, 1", "jadd j1, j1, j10", "jldi j10, 20", "jshl j1, j1, j10",
          "jld j2, %s, 0" % p, "jldi j10, 1", "jadd j2, j2, j10", "jdiv j1, j1, j2")
    def entry(field, by):               # the entry of the one she chose (RSEL): one field, one more or one less
        gl("j4", RSEL); J("jldi j10, 4", "jshl j7, j4, j10"); li("j10", B + TAB); J("jadd j7, j7, j10")
        J("jld j1, j7, %d" % field, "jldi j10, %d" % by, "jadd j1, j1, j10", "jst j1, j7, %d" % field)
    PAL = g["PAL"]
    _cs = open(COMER_SRC, encoding="utf-8").read()
    CHEAD = int(re.search(r"^CHEAD = (\d+)", _cs, re.M).group(1))                  # a line of "comidas": its fields, then its tones
    TN_LIDX, TN_LNUM = (int(x) for x in re.search(r"^TN_KEYS, TN_TMP, TN_PAL, TN_LIDX, TN_LNUM.*= \d+, \d+, \d+, (\d+), (\d+)", _cs, re.M).groups())
    F_WORTH, F_GROWN = g["F_WORTH"], g["F_GROWN"]
    st, setg, incg = g["st"], g["setg"], g["incg"]
    def gl(r, off): li("j6", B); J("jld %s, j6, %d" % (r, off))
    def gs(r, off): li("j6", B); J("jst %s, j6, %d" % (r, off))
    def inc(off): gl("j1", off); J("jldi j10, 1", "jadd j1, j1, j10"); gs("j1", off)
    o("; ---- her freedom: rest, think or give, by her own luck and her own count (see gen_luma.py: free_routine)")
    o("r_free_load:                    ; her conclusions, as the folder kept them (none: all zero)")
    li("j1", int.from_bytes(b"carta1", "little")); gs("j1", LC1); li("j1", int.from_bytes(b"libre", "little")); gs("j1", LLB)
    li("j11", B + LLB); J("jldi j12, 5", "jcall r_open"); ld("j9", "FH"); J("jjn j9, lbl_done")
    J("jldi j10, 5"); li("j11", B); J("jldi j12, 56", "jcall r_file")
    J("jldi j10, 5"); li("j11", B + LASTORG); J("jldi j12, 8", "jcall r_file")
    J("jldi j10, 5"); li("j11", B + N3); J("jldi j12, 16", "jcall r_file")
    J("jldi j10, 5"); li("j11", B + PALS); J("jldi j12, 192", "jcall r_file")
    J("jldi j10, 5"); li("j11", B + NVIS); J("jldi j12, %d" % (8 + 16 * TABN), "jcall r_file")
    J("jldi j10, 5"); li("j11", B + N4); J("jldi j12, 24", "jcall r_file")
    J("jldi j10, 5"); li("j11", B + RD.R); J("jldi j12, %d" % RD.KEPT, "jcall r_file", "jldi j10, 7", "jcall r_file")
    o("lbl_done:")
    J("jret")
    o("r_free_save:")
    J("jcall r_cable_flush            ; (her new living cables, if any, into her book: gen_leer.py)")
    J("jldi j10, 12"); li("j11", B + LLB); J("jldi j12, 5", "jcall r_tocar")
    li("j11", B + LLB); J("jldi j12, 5", "jcall r_open"); ld("j9", "FH"); J("jjn j9, lbs_done")
    J("jldi j10, 6"); li("j11", B); J("jldi j12, 56", "jcall r_file")
    J("jldi j10, 6"); li("j11", B + LASTORG); J("jldi j12, 8", "jcall r_file")
    J("jldi j10, 6"); li("j11", B + N3); J("jldi j12, 16", "jcall r_file")
    J("jldi j10, 6"); li("j11", B + PALS); J("jldi j12, 192", "jcall r_file")
    J("jldi j10, 6"); li("j11", B + NVIS); J("jldi j12, %d" % (8 + 16 * TABN), "jcall r_file")
    J("jldi j10, 6"); li("j11", B + N4); J("jldi j12, 24", "jcall r_file")
    J("jldi j10, 6"); li("j11", B + RD.R); J("jldi j12, %d" % RD.KEPT, "jcall r_file", "jldi j10, 7", "jcall r_file")
    o("lbs_done:")
    J("jret")
    # ---- SHE EATS WHAT IS NEW ON THE DISKS (the Capitan, 2026-11-23: "que coma de todo... conectalo"; "que no copie
    # libros o codigo, que los lea desde el mismo lugar donde estan"; "la diff: si algo ya lo sabe, para que aprender lo
    # mismo"). Each time a round of hers ends (r_free: an event of hers, never a timer) she asks the kernel what is new
    # and quiet in the host's folders (39: JANAX_VIGIA, set by luma.sh; the kernel's own rules leave out hidden, system
    # and administrator places, and her own house). Nothing new: one request, nothing else. Something new is looked at
    # where it is, every byte: a zero byte says it is not text. Text gets its print (FNV-1a of all its bytes), and a
    # book of the disk on her shelf, "libro-disco-<16 hex>" (the print of its PATH: a file written again is the same
    # book, never a second one), holds only that print and the address. Nothing is copied: her reader goes there and
    # reads it in its place (lectura.inc, scan_file). THE DIFFERENCE: if the book already holds the same print, she
    # knew it already, and nothing is written. Her room, made the first time: the host's handle, the path's length,
    # the print, the print the book had, the label (64), the path (4096, the kernel's own room for a path), a piece of
    # the file (64 KB, looked at piece by piece: a file of any size fits).
    HE_PATH, HE_BUF, HE_PN = 128, 128 + 4096, 65536
    HE_X = HE_BUF + HE_PN    # its size as read now, the print and size its book had, lines, labelled lines, where a line is
    HE_RG = 96               # the label of a record: "registro-disco-" and the print of its path (31 bytes)
    # WHAT IS NOT TEXT IS FOOD TOO (the Capitan, 2026-11-30: "la despensa ya tiene lo suyo: esto entra como comida, aunque
    # lo pueda usar de imagen si quiere"; "no quiero un parche para cada tipo de archivo"). ONE RULE, any file: its bytes are
    # colours, three a particle, in their order. The cloud is as big as her own plate (PW_ x PH_ of gen_comer.py, the
    # cells a meal falls into): a smaller file is all of it, a bigger one is looked at evenly, a triple every n/P. The
    # figure is split from its ground by Otsu on the luminance, the file's own two populations of light (imagen_a_nube.py,
    # the same rule). The cloud goes into her house ("nube-disco-" and the print of its path) and its line into her
    # pantry, named "../casa/<label>" (the kernel runs in bin\, beside casa\): it is eaten from her next birth on, a
    # bite at a time (BOCADO). No format is read: a picture, a song or a program are the same, colours.
    _pw, _ph = (int(x) for x in re.search(r"^PW_, PH_ = (\d+), (\d+)", open(COMER_SRC, encoding="utf-8").read(), re.M).groups())
    HP_P = _pw * _ph                     # the cells of her plate
    HP0 = HE_X + 64                      # vars: +0 n, +8 P, +16 W, +24 H, +32 i, +40 cloud bytes, +56 particles, +64 cut,
    HP_LAB = 72                          # +72 the label (27), +104 the pantry's line (73), +200 its header (37)
    HP_LINE, HP_HDR = 104, 200
    HP_HIST = HP0 + 256                  # 256 counts
    HP_LUM = HP_HIST + 2048              # a luminance per cell
    HP_RGB = HP_LUM + HP_P               # three bytes per cell, as read
    HP_NUB = HP_RGB + 3 * HP_P           # the cloud: 28 + its bits + its colours
    HP_SZ = 256 + 2048 + HP_P + 3 * HP_P + 28 + (HP_P + 7) // 8 + 3 * HP_P + 8
    def he_room(r): ld(r, "HOSTR")
    o("r_host_eat:")
    he_room("j1"); J("jjnz j1, he_go"); li("j1", HE_X + 64 + HP_SZ); J("jcall r_alloc"); st("j0", "HOSTR")
    o("he_go:")
    he_room("j9"); J("jldi j10, 39", "jldi j11, %d" % HE_PATH, "jadd j11, j9, j11"); li("j12", 4096); J("jcall r_tocar")
    J("jjn j13, he_r", "jjz j13, he_r"); he_room("j9"); J("jst j13, j9, 8")
    o("  ; (ANOTHER BEING'S MEMORY IS NOT A BOOK: a name all in hexadecimal, an even count of 0-9 and a-f, is how Janax keeps")
    o("  ;  a being's house, the kernel's own rule for labels; it is left to its owner)")
    J("jld j4, j9, 8", "jldi j3, 0", "jldi j6, 0")
    o("he_nm:")
    J("jjz j4, he_nme", "jldi j10, 1", "jsub j4, j4, j10", "jldi j10, %d" % HE_PATH, "jadd j10, j9, j10", "jadd j10, j10, j4", "jldb j5, j10, 0",
      "jldi j10, 92", "jsub j10, j5, j10", "jjz j10, he_nme", "jldi j10, 47", "jsub j10, j5, j10", "jjz j10, he_nme", "jldi j10, 1", "jadd j3, j3, j10",
      "jldi j10, 48", "jsub j10, j5, j10", "jjn j10, he_nx", "jldi j10, 58", "jsub j10, j5, j10", "jjn j10, he_nm",
      "jldi j10, 97", "jsub j10, j5, j10", "jjn j10, he_nx", "jldi j10, 103", "jsub j10, j5, j10", "jjn j10, he_nm")
    o("he_nx:")
    J("jldi j6, 1", "jjmp he_nm")
    o("he_nme:")
    J("jjnz j6, he_lab", "jjz j3, he_lab", "jldi j10, 1", "jand j10, j3, j10", "jjz j10, he_r")
    o("he_lab:")
    o("  ; (its label: \"libro-disco-\" and the print of its path)")
    for k, ch in enumerate(b"libro-disco-"):
        J("jldi j10, %d" % ch, "jstb j10, j9, %d" % (64 + k))
    li("j1", 0xcbf29ce484222325); li("j2", 0x100000001b3); J("jldi j3, 0", "jld j4, j9, 8")
    o("he_h:")
    J("jsub j10, j3, j4", "jjnn j10, he_hx", "jldi j10, %d" % HE_PATH, "jadd j10, j9, j10", "jadd j10, j10, j3", "jldb j5, j10, 0",
      "jxor j1, j1, j5", "jmul j1, j1, j2", "jldi j10, 1", "jadd j3, j3, j10", "jjmp he_h")
    o("he_hx:")
    J("jldi j3, 0")
    o("he_x:")
    J("jldi j10, 2", "jshl j10, j3, j10", "jldi j5, 60", "jsub j5, j5, j10", "jshr j5, j1, j5", "jldi j10, 15", "jand j5, j5, j10",
      "jldi j10, 10", "jsub j10, j5, j10", "jjn j10, he_d", "jldi j10, 39", "jadd j5, j5, j10")
    o("he_d:")
    J("jldi j10, 48", "jadd j5, j5, j10", "jadd j10, j9, j3", "jstb j5, j10, 76", "jldi j10, 1", "jadd j3, j3, j10", "jldi j10, 16", "jsub j10, j3, j10", "jjnz j10, he_x")
    o("  ; (the file of the host, open to read, where it is)")
    J("jldi j10, 37", "jldi j11, %d" % HE_PATH, "jadd j11, j9, j11", "jld j12, j9, 8", "jcall r_tocar", "jjn j13, he_r"); he_room("j9"); J("jst j13, j9, 0")
    li("j1", 0xcbf29ce484222325); J("jst j1, j9, 16"); li("j10", HE_X); J("jadd j10, j9, j10", "jst j14, j10, 0")
    o("he_piece:                       ; (a piece, looked at: text or not, and its print)")
    he_room("j9"); J("jld j1, j9, 0"); st("j1", "FH"); J("jldi j10, 5", "jldi j11, %d" % HE_BUF, "jadd j11, j9, j11"); li("j12", HE_PN); J("jcall r_file")
    J("jjn j13, he_done", "jjz j13, he_done"); he_room("j9"); J("jld j1, j9, 16"); li("j2", 0x100000001b3); J("jldi j3, 0", "jldi j4, %d" % HE_BUF, "jadd j4, j9, j4")
    o("he_z:")
    J("jsub j10, j3, j13", "jjnn j10, he_w", "jadd j10, j4, j3", "jldb j5, j10, 0", "jjz j5, he_bin", "jxor j1, j1, j5", "jmul j1, j1, j2", "jldi j10, 1", "jadd j3, j3, j10", "jjmp he_z")
    o("he_w:")
    J("jst j1, j9, 16"); li("j10", HE_X); J("jadd j10, j9, j10", "jld j11, j10, 0", "jadd j11, j11, j13", "jst j11, j10, 0", "jjmp he_piece")
    o("he_bin:                         ; (a zero byte: not text, not a book: food as colours)")
    J("jcall he_shut", "jcall he_pic", "jret")
    o("he_done:                        ; (text, all of it: does she have its book? on her shelf, or waiting its turn)")
    o("  ; (ONE BOOK AT A TIME: when she is born every book waits its turn, its label with an \"e\" before it, gen_leer.py")
    o("  ;  r_un_libro. A book of the disk is the same book waiting: she looks for it by both names)")
    J("jcall he_shut"); he_room("j9"); J("jst j14, j9, 24", "jldi j10, 101", "jstb j10, j9, 63")
    o("  ; (A RECORD IS NOT A BOOK: if she knows it as one, registro-disco-, it is left where it is, uneaten)")
    for k, ch in enumerate(b"registro-disco-"):
        J("jldi j10, %d" % ch, "jstb j10, j9, %d" % (HE_RG + k))
    J("jldi j3, 0")
    o("he_rgc:")
    J("jadd j10, j9, j3", "jldb j11, j10, 76", "jstb j11, j10, %d" % (HE_RG + 15), "jldi j10, 1", "jadd j3, j3, j10", "jldi j10, 16", "jsub j10, j3, j10", "jjnz j10, he_rgc")
    he_room("j9"); J("jldi j11, %d" % HE_RG, "jadd j11, j9, j11", "jldi j12, 31", "jcall r_open"); ld("j1", "FH"); J("jjn j1, he_r")
    he_room("j9"); J("jldi j10, 5"); li("j11", HE_X + 8); J("jadd j11, j9, j11", "jldi j12, 8", "jcall r_file", "jadd j5, j13, j14", "jldi j10, 7", "jcall r_file")
    J("jldi j10, 8", "jsub j10, j5, j10", "jjz j10, he_r", "jldi j10, 12"); he_room("j9"); J("jldi j11, %d" % HE_RG, "jadd j11, j9, j11", "jldi j12, 31", "jcall r_tocar")
    for off, n, found in ((64, 28, "he_have"), (63, 29, "he_have")):
        he_room("j9"); J("jldi j11, %d" % off, "jadd j11, j9, j11", "jldi j12, %d" % n, "jcall r_open"); ld("j1", "FH"); J("jjn j1, he_r")
        he_room("j9"); J("jldi j10, 5"); li("j11", HE_X + 8); J("jadd j11, j9, j11", "jldi j12, 16", "jcall r_file"); he_room("j9"); J("jldi j10, 8", "jsub j13, j13, j10", "jst j13, j9, 32", "jldi j10, 7", "jcall r_file")
        he_room("j9"); J("jldi j10, %d" % off, "jst j10, j9, 40", "jldi j10, %d" % n, "jst j10, j9, 48", "jld j1, j9, 32", "jldi j10, 8", "jsub j1, j1, j10", "jjz j1, %s" % found)
        o("  ; (not under this name: the empty file the asking made goes away)")
        J("jldi j10, 12", "jldi j11, %d" % off, "jadd j11, j9, j11", "jldi j12, %d" % n, "jcall r_tocar")
    o("  ; (new to her: a book of her shelf)")
    he_room("j9"); J("jldi j10, 64", "jst j10, j9, 40", "jldi j10, 28", "jst j10, j9, 48", "jjmp he_write")
    o("he_have:                        ; (she has it: the same print, she knew it; another, the book anew where it is, in silence)")
    he_room("j9"); li("j10", HE_X + 8); J("jadd j10, j9, j10", "jld j1, j10, 0", "jld j2, j9, 16", "jsub j1, j1, j2", "jjz j1, he_r", "jcall he_record", "jjnz j0, he_r")
    o("he_write:                       ; (the book at the name in 40, 48: its print and its address)")
    he_room("j9"); J("jldi j10, 12", "jld j11, j9, 40", "jadd j11, j9, j11", "jld j12, j9, 48", "jcall r_tocar")
    he_room("j9"); J("jld j11, j9, 40", "jadd j11, j9, j11", "jld j12, j9, 48", "jcall r_open"); ld("j1", "FH"); J("jjn j1, he_r")
    he_room("j9"); J("jldi j10, 6", "jldi j11, 16", "jadd j11, j9, j11", "jldi j12, 8", "jcall r_file")
    he_room("j9"); J("jldi j10, 6"); li("j11", HE_X); J("jadd j11, j9, j11", "jldi j12, 8", "jcall r_file")
    he_room("j9"); J("jldi j10, 6", "jldi j11, %d" % HE_PATH, "jadd j11, j9, j11", "jld j12, j9, 8", "jcall r_file", "jldi j10, 7", "jcall r_file")
    o("  ; (and she says so, in her own voice: \"me comi\" and where, a line of her talk and of her panel; the Capitan:")
    o("  ; \"quiero que avise con un saludo que se lo comio\". Only what is new to her: a book she had, changed, is")
    o("  ; taken anew in silence, or what rewrites itself all day would fill her talk)")
    he_room("j9"); J("jld j1, j9, 32", "jldi j10, 8", "jsub j1, j1, j10", "jjz j1, he_r", "jldi j7, %d" % HE_BUF, "jadd j7, j9, j7")
    for k, ch in enumerate("me comí ".encode()):
        J("jldi j10, %d" % ch, "jstb j10, j7, %d" % k)
    J("jldi j3, 0", "jld j4, j9, 8")
    o("he_say:")
    J("jsub j10, j3, j4", "jjnn j10, he_said", "jldi j10, %d" % HE_PATH, "jadd j10, j9, j10", "jadd j10, j10, j3", "jldb j5, j10, 0",
      "jadd j10, j7, j3", "jstb j5, j10, %d" % len("me comí ".encode()), "jldi j10, 1", "jadd j3, j3, j10", "jjmp he_say")
    o("he_said:")
    J("jldi j10, %d" % len("me comí ".encode()), "jadd j3, j4, j10", "jadd j2, j7, j14", "jldi j1, 1"); setg("GREET", 1); J("jcall r_dlg_write"); setg("GREET", 0); setg("CHANGED", 1)
    o("he_r:")
    J("jret")
    o("he_record:                      ; A RECORD, NOT A BOOK (the Capitan, 2026-11-24: la estamos intoxicando con logs: cuando")
    o("                                ; detecte una estructura de logs, que no se la coma). A book she had changed: if what it")
    o("                                ; was is still there whole (the print of its first bytes, as many as it had, is the print")
    o("                                ; it had) and more than half of its lines begin with a number or a word with a colon, it")
    o("                                ; is a record that grows at its end, not a book: its book becomes registro-disco-, uneaten")
    o("                                ; for ever. Both, so a diary written at its end is still a book. -> j0 = 1 if it was one")
    he_room("j9"); li("j10", HE_X); J("jadd j10, j9, j10", "jld j1, j10, 16", "jld j2, j10, 0", "jsub j2, j2, j1", "jjn j2, hrc_no", "jjz j1, hrc_no")
    J("jldi j10, 37", "jldi j11, %d" % HE_PATH, "jadd j11, j9, j11", "jld j12, j9, 8", "jcall r_tocar", "jjn j13, hrc_no"); he_room("j9"); J("jst j13, j9, 0")
    li("j10", HE_X); J("jadd j10, j9, j10", "jst j14, j10, 24", "jst j14, j10, 32", "jst j14, j10, 40", "jst j14, j10, 48"); li("j1", 0xcbf29ce484222325); J("jst j1, j10, 56")
    o("hrc_p:")
    he_room("j9"); J("jld j1, j9, 0"); st("j1", "FH"); J("jldi j10, 5", "jldi j11, %d" % HE_BUF, "jadd j11, j9, j11"); li("j12", HE_PN); J("jcall r_file")
    J("jjn j13, hrc_e", "jjz j13, hrc_e"); he_room("j9"); li("j10", HE_X); J("jadd j6, j9, j10", "jld j1, j6, 56", "jld j7, j6, 40", "jld j8, j6, 48", "jld j11, j6, 24", "jld j12, j6, 32")
    li("j2", 0x100000001b3); J("jldi j3, 0", "jldi j4, %d" % HE_BUF, "jadd j4, j9, j4")
    o("hrc_b:                          ; (each byte: its print while within what it was; where its line is)")
    J("jsub j10, j3, j13", "jjnn j10, hrc_w", "jadd j10, j4, j3", "jldb j5, j10, 0", "jld j10, j6, 16", "jsub j10, j8, j10", "jjnn j10, hrc_s", "jxor j1, j1, j5", "jmul j1, j1, j2")
    o("hrc_s:")
    J("jldi j10, 1", "jadd j8, j8, j10", "jadd j3, j3, j10", "jldi j10, 10", "jsub j10, j5, j10", "jjnz j10, hrc_nl", "jldi j7, 0", "jjmp hrc_b")
    o("hrc_nl:")
    J("jldi j10, 2", "jsub j10, j7, j10", "jjz j10, hrc_b", "jldi j10, 32", "jsub j10, j5, j10", "jjz j10, hrc_sp", "jldi j10, 9", "jsub j10, j5, j10", "jjz j10, hrc_sp", "jldi j10, 13", "jsub j10, j5, j10", "jjz j10, hrc_b")
    J("jjnz j7, hrc_tk", "jldi j10, 1", "jadd j11, j11, j10", "jldi j7, 1", "jldi j10, 48", "jsub j10, j5, j10", "jjn j10, hrc_b", "jldi j10, 58", "jsub j10, j5, j10", "jjnn j10, hrc_b", "jjmp hrc_lb")
    o("hrc_tk:                         ; (in its first word: a colon makes it a label)")
    J("jldi j10, 58", "jsub j10, j5, j10", "jjnz j10, hrc_b")
    o("hrc_lb:")
    J("jldi j10, 1", "jadd j12, j12, j10", "jldi j7, 2", "jjmp hrc_b")
    o("hrc_sp:")
    J("jjz j7, hrc_b", "jldi j7, 2", "jjmp hrc_b")
    o("hrc_w:")
    J("jst j1, j6, 56", "jst j7, j6, 40", "jst j8, j6, 48", "jst j11, j6, 24", "jst j12, j6, 32", "jjmp hrc_p")
    o("hrc_e:")
    J("jcall he_shut"); he_room("j9"); li("j10", HE_X); J("jadd j6, j9, j10", "jld j1, j6, 56", "jld j2, j6, 8", "jsub j1, j1, j2", "jjnz j1, hrc_no")
    J("jld j1, j6, 32", "jadd j1, j1, j1", "jld j2, j6, 24", "jsub j1, j1, j2", "jjn j1, hrc_no", "jjz j1, hrc_no")
    o("  ; (a record: its book goes, and it is known by its other name: its print, its size and its address)")
    J("jldi j10, 12"); he_room("j9"); J("jld j11, j9, 40", "jadd j11, j9, j11", "jld j12, j9, 48", "jcall r_tocar")
    he_room("j9"); J("jldi j11, %d" % HE_RG, "jadd j11, j9, j11", "jldi j12, 31", "jcall r_open"); ld("j1", "FH"); J("jjn j1, hrc_y")
    he_room("j9"); J("jldi j10, 6", "jldi j11, 16", "jadd j11, j9, j11", "jldi j12, 8", "jcall r_file")
    he_room("j9"); J("jldi j10, 6"); li("j11", HE_X); J("jadd j11, j9, j11", "jldi j12, 8", "jcall r_file")
    he_room("j9"); J("jldi j10, 6", "jldi j11, %d" % HE_PATH, "jadd j11, j9, j11", "jld j12, j9, 8", "jcall r_file", "jldi j10, 7", "jcall r_file")
    o("hrc_y:")
    J("jldi j0, 1", "jret")
    o("hrc_no:")
    J("jldi j0, 0", "jret")
    o("he_shut:                        ; (the file of the host closed)")
    he_room("j9"); J("jld j1, j9, 0"); st("j1", "FH"); J("jldi j10, 7", "jcall r_file", "jret")
    o("he_pic:                         ; FOOD AS COLOURS (see HP_ above): the host file in HE_PATH, as a cloud in her house")
    def pv(r):                           # r = her mouth's room + HP0 (the picture's vars)
        he_room(r); li("j10", HP0); J("jadd %s, %s, j10" % (r, r))
    def at(r, off):                      # r = her mouth's room + off
        he_room(r); li("j10", off); J("jadd %s, %s, j10" % (r, r))
    he_room("j9"); J("jldi j10, 37", "jldi j11, %d" % HE_PATH, "jadd j11, j9, j11", "jld j12, j9, 8", "jcall r_tocar", "jjn j13, hp_r")
    pv("j7"); J("jst j13, j7, 48"); st("j13", "FH")
    J("jldi j10, 38", "jldi j11, -1", "jldi j12, 0", "jcall r_file"); pv("j7"); J("jst j13, j7, 0")
    o("  ; (P: every triple, or her plate's cells if there are more)")
    J("jldi j10, 3", "jdiv j1, j13, j10", "jjz j1, hp_close"); li("j10", HP_P); J("jsub j2, j1, j10", "jjn j2, hp_p"); li("j1", HP_P)
    o("hp_p:")
    J("jst j1, j7, 8", "jldi j2, 1")
    o("hp_w:                           ; (W: the least side whose square holds them; H: the rows they need)")
    J("jmul j3, j2, j2", "jsub j3, j3, j1", "jjnn j3, hp_wd", "jldi j10, 1", "jadd j2, j2, j10", "jjmp hp_w")
    o("hp_wd:")
    J("jst j2, j7, 16", "jadd j3, j1, j2", "jldi j10, 1", "jsub j3, j3, j10", "jdiv j3, j3, j2", "jst j3, j7, 24", "jst j14, j7, 32")
    o("hp_rd:                          ; (triple i: at 3 x (i x (n / 3) / P), three bytes)")
    pv("j7"); J("jld j1, j7, 32", "jld j2, j7, 8", "jsub j10, j1, j2", "jjnn j10, hp_read")
    J("jld j3, j7, 0", "jldi j10, 3", "jdiv j3, j3, j10", "jmul j3, j3, j1", "jdiv j3, j3, j2", "jldi j10, 3", "jmul j11, j3, j10")
    J("jld j1, j7, 48"); st("j1", "FH"); J("jldi j10, 38", "jldi j12, 0", "jcall r_file")
    pv("j7"); J("jld j1, j7, 32", "jldi j10, 3", "jmul j1, j1, j10"); at("j11", HP_RGB); J("jadd j11, j11, j1")
    J("jldi j10, 5", "jldi j12, 3", "jcall r_file", "jldi j10, 3", "jsub j10, j13, j10", "jjnz j10, hp_read")
    pv("j7"); J("jld j1, j7, 32", "jldi j10, 1", "jadd j1, j1, j10", "jst j1, j7, 32", "jjmp hp_rd")
    o("hp_read:                        ; (what was read is what it is: P is the triples that came)")
    pv("j7"); J("jld j1, j7, 32", "jst j1, j7, 8", "jld j1, j7, 48"); st("j1", "FH"); J("jldi j10, 7", "jcall r_file")
    pv("j7"); J("jld j1, j7, 8", "jjz j1, hp_r")
    o("  ; (the light of each one, and how many of each light)")
    at("j1", HP_HIST); J("jldi j2, 256")
    o("hp_h0:")
    J("jst j14, j1, 0", "jldi j10, 8", "jadd j1, j1, j10", "jldi j10, 1", "jsub j2, j2, j10", "jjnz j2, hp_h0")
    at("j3", HP_RGB); at("j4", HP_LUM); at("j5", HP_HIST); pv("j7"); J("jld j6, j7, 8", "jldi j1, 0")
    o("hp_l:")
    J("jsub j10, j1, j6", "jjnn j10, hp_ld", "jldb j2, j3, 0", "jldi j10, 299", "jmul j2, j2, j10", "jldb j8, j3, 1", "jldi j10, 587",
      "jmul j8, j8, j10", "jadd j2, j2, j8", "jldb j8, j3, 2", "jldi j10, 114", "jmul j8, j8, j10", "jadd j2, j2, j8", "jldi j10, 1000",
      "jdiv j2, j2, j10", "jadd j10, j4, j1", "jstb j2, j10, 0", "jldi j10, 3", "jshl j2, j2, j10", "jadd j2, j2, j5", "jld j10, j2, 0",
      "jldi j8, 1", "jadd j10, j10, j8", "jst j10, j2, 0", "jldi j10, 3", "jadd j3, j3, j10", "jldi j10, 1", "jadd j1, j1, j10", "jjmp hp_l")
    o("hp_ld:")
    o("  ; (OTSU: the cut whose two sides are most apart, wb x wf x (mean below - mean above)^2, the means x 256; the")
    o("  ;  first of the largest, as imagen_a_nube.py)")
    at("j5", HP_HIST); pv("j7"); J("jld j6, j7, 8", "jldi j1, 0", "jldi j2, 0")
    o("hp_s:")
    J("jldi j10, 3", "jshl j3, j1, j10", "jadd j3, j3, j5", "jld j3, j3, 0", "jmul j3, j3, j1", "jadd j2, j2, j3", "jldi j10, 1",
      "jadd j1, j1, j10", "jldi j10, 256", "jsub j10, j1, j10", "jjnz j10, hp_s")
    J("jldi j1, 0", "jldi j3, 0", "jldi j4, 0", "jldi j8, -1", "jst j14, j7, 64")
    o("hp_t:                           ; (j1 t, j2 the whole sum, j3 wb, j4 sb, j8 the best)")
    J("jldi j10, 3", "jshl j11, j1, j10", "jadd j11, j11, j5", "jld j11, j11, 0", "jadd j3, j3, j11", "jjz j3, hp_tn",
      "jsub j12, j6, j3", "jjz j12, hp_td", "jmul j11, j11, j1", "jadd j4, j4, j11")
    J("jldi j10, 8", "jshl j11, j4, j10", "jdiv j11, j11, j3", "jsub j13, j2, j4", "jshl j13, j13, j10", "jdiv j13, j13, j12",
      "jsub j11, j11, j13", "jmul j11, j11, j11", "jmul j12, j12, j3", "jmul j11, j11, j12", "jsub j10, j11, j8", "jjn j10, hp_tn", "jjz j10, hp_tn",
      "jadd j8, j11, j14", "jst j1, j7, 64")
    o("hp_tn:")
    J("jldi j10, 1", "jadd j1, j1, j10", "jldi j10, 256", "jsub j10, j1, j10", "jjnz j10, hp_t")
    o("hp_td:")
    o("  ; (the cloud: .nube 3, one level, W x H cells; a cell is a particle when it is lighter than the cut)")
    at("j1", HP_NUB)
    cab = b"NUBE" + bytes([3, 0, 0, 0x80, 0x3F, 0, 0, 1, 0, 0, 0x80, 0x3F]) + bytes(8)
    for i, b_ in enumerate(cab):
        J("jldi j2, %d" % b_, "jstb j2, j1, %d" % i)
    pv("j7"); J("jld j2, j7, 16", "jstb j2, j1, 24", "jldi j10, 8", "jshr j2, j2, j10", "jstb j2, j1, 25",
                "jld j2, j7, 24", "jstb j2, j1, 26", "jshr j2, j2, j10", "jstb j2, j1, 27")
    J("jld j2, j7, 16", "jld j3, j7, 24", "jmul j2, j2, j3", "jldi j10, 7", "jadd j2, j2, j10", "jldi j10, 3", "jshr j2, j2, j10", "jst j2, j7, 40")
    J("jldi j10, 28", "jadd j3, j1, j10", "jadd j4, j2, j14")
    o("hp_b0:")
    J("jjz j4, hp_b0d", "jstb j14, j3, 0", "jldi j10, 1", "jadd j3, j3, j10", "jsub j4, j4, j10", "jjmp hp_b0")
    o("hp_b0d:                         ; (j3: where the colours go)")
    at("j4", HP_LUM); at("j5", HP_RGB); pv("j7"); J("jld j6, j7, 8", "jld j8, j7, 64", "jldi j2, 0", "jst j14, j7, 56")
    at("j1", HP_NUB)
    o("hp_c:")
    J("jsub j10, j2, j6", "jjnn j10, hp_cd", "jadd j10, j4, j2", "jldb j10, j10, 0", "jsub j10, j8, j10", "jjnn j10, hp_cn")
    J("jldi j10, 3", "jshr j11, j2, j10", "jadd j11, j11, j1", "jldb j12, j11, 28", "jldi j10, 7", "jand j10, j2, j10", "jldi j13, 1",
      "jshl j13, j13, j10", "jor j12, j12, j13", "jstb j12, j11, 28")
    J("jldi j10, 3", "jmul j11, j2, j10", "jadd j11, j11, j5", "jldb j12, j11, 0", "jstb j12, j3, 0", "jldb j12, j11, 1", "jstb j12, j3, 1",
      "jldb j12, j11, 2", "jstb j12, j3, 2", "jldi j10, 3", "jadd j3, j3, j10", "jld j10, j7, 56", "jldi j12, 1", "jadd j10, j10, j12", "jst j10, j7, 56")
    o("hp_cn:")
    J("jldi j10, 1", "jadd j2, j2, j10", "jjmp hp_c")
    o("hp_cd:                          ; (no particle at all, nothing to eat: a black file)")
    J("jld j10, j7, 56", "jjz j10, hp_r", "jsub j3, j3, j1", "jst j3, j7, 40")
    o("  ; (her label for it: \"nube-disco-\" and the print of its path, the one her mouth made at 76)")
    pv("j7"); he_room("j9")
    for k, ch in enumerate(b"nube-disco-"):
        J("jldi j10, %d" % ch, "jstb j10, j7, %d" % (HP_LAB + k))
    J("jldi j3, 0")
    o("hp_lb:")
    J("jadd j10, j9, j3", "jldb j11, j10, 76", "jadd j10, j7, j3", "jstb j11, j10, %d" % (HP_LAB + 11), "jldi j10, 1", "jadd j3, j3, j10",
      "jldi j10, 16", "jsub j10, j3, j10", "jjnz j10, hp_lb")
    o("  ; (she has it already, the same bytes: nothing new)")
    pv("j11"); J("jldi j10, %d" % HP_LAB, "jadd j11, j11, j10", "jldi j12, 27", "jcall r_open"); ld("j1", "FH"); J("jjn j1, hp_r")
    J("jldi j10, 38", "jldi j11, -1", "jldi j12, 0", "jcall r_file", "jadd j5, j13, j14", "jldi j10, 7", "jcall r_file")
    pv("j7"); J("jld j1, j7, 40", "jsub j1, j1, j5", "jjz j1, hp_r")
    J("jldi j10, 12", "jldi j11, %d" % HP_LAB, "jadd j11, j7, j11", "jldi j12, 27", "jcall r_tocar")
    pv("j11"); J("jldi j10, %d" % HP_LAB, "jadd j11, j11, j10", "jldi j12, 27", "jcall r_open"); ld("j1", "FH"); J("jjn j1, hp_r")
    at("j11", HP_NUB); pv("j7"); J("jld j12, j7, 40", "jldi j10, 6", "jcall r_file", "jldi j10, 7", "jcall r_file")
    o("  ; (her pantry: one line more, \"<bytes> ../casa/<label in hex>\", and its head counted again)")
    pv("j7"); J("jld j1, j7, 40", "jldi j2, 9", "jldi j10, %d" % HP_LINE, "jadd j3, j7, j10", "jcall r_put_num")
    pv("j7")
    for k, ch in enumerate(b" ../casa/"):
        J("jldi j10, %d" % ch, "jstb j10, j7, %d" % (HP_LINE + 9 + k))
    J("jldi j3, 0")
    o("hp_lh:")
    J("jadd j10, j7, j3", "jldb j11, j10, %d" % HP_LAB, "jldi j10, 4", "jshr j12, j11, j10", "jldi j10, 15", "jand j11, j11, j10")
    for r_ in ("j12", "j11"):
        J("jldi j10, 10", "jsub j10, %s, j10" % r_, "jjn j10, hp_d%s" % r_, "jldi j10, 39", "jadd %s, %s, j10" % (r_, r_))
        o("hp_d%s:" % r_)
        J("jldi j10, 48", "jadd %s, %s, j10" % (r_, r_))
    J("jadd j10, j3, j3", "jadd j10, j10, j7", "jstb j12, j10, %d" % (HP_LINE + 18), "jstb j11, j10, %d" % (HP_LINE + 19),
      "jldi j10, 1", "jadd j3, j3, j10", "jldi j10, 27", "jsub j10, j3, j10", "jjnz j10, hp_lh")
    J("jldi j10, 10", "jstb j10, j7, %d" % (HP_LINE + 72))
    for i, ch in enumerate(b"despensa"):
        J("jldi j10, %d" % ch, "jstb j10, j7, %d" % (HP_HDR + 40 + i))
    J("jldi j11, %d" % (HP_HDR + 40), "jadd j11, j7, j11", "jldi j12, 8", "jcall r_open"); ld("j1", "FH"); J("jjn j1, hp_r")
    pv("j11"); J("jldi j10, %d" % HP_HDR, "jadd j11, j11, j10", "jldi j12, 37", "jldi j10, 5", "jcall r_file", "jldi j10, 37", "jsub j10, j13, j10", "jjnz j10, hp_pclose")
    J("jldi j10, 38", "jldi j11, -1", "jldi j12, 0", "jcall r_file")
    pv("j11"); J("jldi j10, %d" % HP_LINE, "jadd j11, j11, j10", "jldi j12, 73", "jldi j10, 6", "jcall r_file")
    pv("j7"); J("jldi j10, %d" % (HP_HDR + 10), "jadd j1, j7, j10", "jldi j2, 6", "jcall r_get_num", "jldi j10, 1", "jadd j1, j0, j10")
    pv("j7"); J("jldi j2, 6", "jldi j10, %d" % (HP_HDR + 10), "jadd j3, j7, j10", "jcall r_put_num")
    pv("j7"); J("jldi j10, %d" % (HP_HDR + 17), "jadd j1, j7, j10", "jldi j2, 9", "jcall r_get_num"); pv("j7"); J("jld j1, j7, 40", "jsub j10, j0, j1", "jjn j10, hp_mx", "jadd j1, j0, j14")
    o("hp_mx:")
    pv("j7"); J("jldi j2, 9", "jldi j10, %d" % (HP_HDR + 17), "jadd j3, j7, j10", "jcall r_put_num")
    pv("j7"); J("jldi j10, %d" % (HP_HDR + 27), "jadd j1, j7, j10", "jldi j2, 9", "jcall r_get_num", "jldi j10, 73", "jadd j1, j0, j10")
    pv("j7"); J("jldi j2, 9", "jldi j10, %d" % (HP_HDR + 27), "jadd j3, j7, j10", "jcall r_put_num")
    J("jldi j10, 38", "jldi j11, 0", "jldi j12, 0", "jcall r_file")
    pv("j11"); J("jldi j10, %d" % HP_HDR, "jadd j11, j11, j10", "jldi j12, 37", "jldi j10, 6", "jcall r_file")
    o("hp_pclose:")
    J("jldi j10, 7", "jcall r_file")
    o("  ; (and she says so: \"me comí \" and where, as her mouth does for a book)")
    he_room("j9"); J("jldi j7, %d" % HE_BUF, "jadd j7, j9, j7")
    for k, ch in enumerate("me comí ".encode()):
        J("jldi j10, %d" % ch, "jstb j10, j7, %d" % k)
    J("jldi j3, 0", "jld j4, j9, 8")
    o("hp_say:")
    J("jsub j10, j3, j4", "jjnn j10, hp_said", "jldi j10, %d" % HE_PATH, "jadd j10, j9, j10", "jadd j10, j10, j3", "jldb j5, j10, 0",
      "jadd j10, j7, j3", "jstb j5, j10, %d" % len("me comí ".encode()), "jldi j10, 1", "jadd j3, j3, j10", "jjmp hp_say")
    o("hp_said:")
    J("jldi j10, %d" % len("me comí ".encode()), "jadd j3, j4, j10", "jadd j2, j7, j14", "jldi j1, 1"); setg("GREET", 1); J("jcall r_dlg_write"); setg("GREET", 0); setg("CHANGED", 1)
    J("jret")
    o("hp_close:")
    pv("j7"); J("jld j1, j7, 48"); st("j1", "FH"); J("jldi j10, 7", "jcall r_file")
    o("hp_r:")
    J("jret")
    o("r_free:")
    J("jcall r_host_eat", "jcall r_pens_free          ; (an act of hers ended: a line of a book of hers, said to her, gen_leer.py)")
    gl("j1", FIRST); J("jjnz j1, fr_go", "jldi j1, 1"); gs("j1", FIRST)
    gl("j1", SLEPT); gs("j1", WOKE); gs("j14", SLEPT)       # (she slept: she is waking now, reborn)
    gl("j1", WOKE); J("jjz j1, fr_same"); RD.gl("j1", RD.NEWST); J("jjz j1, fr_same"); inc(S4)   # (she woke made of something new: sleeping paid)
    o("fr_same:")
    gl("j1", PMARK); J("jjz j1, fr_go")
    o("  ; (born again: the colours she had painted herself, over the ones her meals gave her at the start)")
    li("j1", B + PALS); li("j2", PAL); J("jldi j3, 24")
    o("fr_pal:")
    J("jld j4, j1, 0", "jst j4, j2, 0", "jldi j10, 8", "jadd j1, j1, j10", "jadd j2, j2, j10", "jldi j10, 1", "jsub j3, j3, j10", "jjnz j3, fr_pal")
    for f in range(NF):
        li("j9", FORMS + 256 * f); J("jcall r_colour")
    setg("CHANGED", 1)
    o("fr_go:")
    gl("j1", WAITF); J("jjz j1, fr_settle")
    ld("j2", "RADIUS"); gl("j3", R0); J("jsub j2, j2, j3", "jjnz j2, fr_touched")
    gl("j1", WAITF); J("jldi j10, 1", "jsub j1, j1, j10"); gs("j1", WAITF); J("jjz j1, fr_settle", "jret")
    o("fr_touched:                     ; a gesture came for her while she was still")
    gs("j14", WAITF); J("jldi j1, 1"); gs("j1", TCH)
    o("fr_settle:                      ; what the act that ends paid")
    gl("j1", ACT); J("jjz j1, fr_choose", "jldi j10, 1", "jsub j2, j1, j10", "jjnz j2, fr_s_think")
    inc(N0); gl("j1", TCH); J("jjz j1, fr_gift"); inc(S0); J("jjmp fr_gift")
    o("fr_s_think:")
    inc(N1); ld("j1", "FRAMES"); gl("j2", F0); J("jsub j1, j1, j2"); gs("j1", LASTF)
    if not RD.ALEGRIA:
        ld("j1", "WINS"); gl("j2", W0); J("jsub j1, j1, j2", "jjz j1, fr_gift"); inc(S1)
    else:                               # HER JOY (gen_leer.py): the thought pays if while it lasted a cell of her body heard another
        RD.gl("j1", RD.CHN); RD.gl("j2", RD.CH0); J("jsub j1, j1, j2", "jjz j1, fr_gift"); inc(S1)
    o("fr_gift:")
    o("fr_saved:")
    gs("j14", TCH); gs("j14", ACT); J("jcall r_free_save")
    o("fr_choose:                      ; no rhythm yet: she thinks; else her wishes, (S + 1/2) / (N + 1) each, and her luck")
    gl("j1", LASTF); J("jjz j1, fr_think")
    for n_, s_, w_ in ((N0, S0, WA), (N1, S1, WB), (N2, S2, WC)):
        gl("j1", s_); J("jadd j1, j1, j1", "jldi j10, 1", "jadd j1, j1, j10", "jldi j10, 20", "jshl j1, j1, j10")
        gl("j2", n_); J("jldi j10, 1", "jadd j2, j2, j10", "jdiv j1, j1, j2"); gs("j1", w_)
    J("jldi j1, 1", "jldi j10, 20", "jshl j1, j1, j10"); gl("j2", N3); J("jldi j10, 1", "jadd j2, j2, j10", "jdiv j1, j1, j2"); gs("j1", WD)
    gl("j1", S4); J("jadd j1, j1, j1", "jldi j10, 1", "jadd j1, j1, j10", "jldi j10, 20", "jshl j1, j1, j10")
    gl("j2", N4); J("jldi j10, 1", "jadd j2, j2, j10", "jdiv j1, j1, j2"); gs("j1", WE)
    RD.gl("j1", RD.S5); J("jadd j1, j1, j1", "jldi j10, 1", "jadd j1, j1, j10", "jldi j10, 20", "jshl j1, j1, j10")
    RD.gl("j2", RD.N5); J("jldi j10, 1", "jadd j2, j2, j10", "jdiv j1, j1, j2"); RD.gs("j1", RD.RWF)
    gl("j1", WA); gl("j2", WB); J("jadd j1, j1, j2"); gl("j2", WC); J("jadd j1, j1, j2"); gl("j2", WD); J("jadd j1, j1, j2")
    gl("j2", WE); J("jadd j1, j1, j2"); RD.gl("j2", RD.RWF); J("jadd j1, j1, j2")
    RD.dialogo_talk_wish(); RD.gl("j2", RD.DWH); J("jadd j1, j1, j2", "jcall r_randmod")     # (and speaking first: gen_leer.py)
    gl("j1", WA); J("jsub j2, j0, j1", "jjn j2, fr_rest")
    gl("j3", WB); J("jsub j2, j2, j3", "jjn j2, fr_think")
    gl("j3", WC); J("jsub j2, j2, j3", "jjn j2, fr_give")
    gl("j3", WD); J("jsub j2, j2, j3", "jjn j2, fr_paint"); gl("j3", WE); J("jsub j2, j2, j3", "jjn j2, fr_sleep")
    RD.gl("j3", RD.DWH); J("jsub j2, j2, j3", "jjn j2, fr_talk", "jjmp fr_read")
    o("fr_rest:                        ; nothing, on purpose, for a breath")
    J("jldi j1, 1"); gs("j1", ACT); gl("j1", LASTF); gs("j1", WAITF); ld("j1", "RADIUS"); gs("j1", R0); J("jret")
    o("fr_think:")
    J("jldi j1, 2"); gs("j1", ACT); ld("j1", "WINS"); gs("j1", W0); ld("j1", "FRAMES"); gs("j1", F0)
    RD.gl("j1", RD.CHN); RD.gs("j1", RD.CH0)
    J("jcall r_gesture", "jret")
    o("fr_give:                        ; a gift, and whom to (the Capitan: \"ama lo invisible cuando es capaz de amar todo lo")
    o("                                ; visible\"): everyone she sees, Razar and each of her creatures, has a count of its own")
    o("                                ; (given, served), and she draws one by the same wish, (S + 1/2) / (N + 1). No rule sends")
    o("                                ; her to anyone: the one she never gave to is the one she knows least, so wants most.")
    J("jcall v_seen", "jldi j10, %d" % (TABN - 1), "jsub j10, j0, j10", "jjn j10, fr_w_n", "jldi j0, %d" % (TABN - 1))
    o("fr_w_n:")
    gs("j0", NVIS); J("jjz j0, fr_think", "jldi j3, 0", "jldi j4, 1"); li("j7", B + TAB + 16)
    o("fr_w_sum:")
    weight("j7"); J("jadd j3, j3, j1", "jldi j10, 16", "jadd j7, j7, j10", "jldi j10, 1", "jadd j4, j4, j10")
    gl("j5", NVIS); J("jsub j10, j4, j5", "jjn j10, fr_w_sum", "jjz j10, fr_w_sum")
    gs("j3", RSUM); J("jadd j1, j3, j14", "jcall r_randmod", "jldi j4, 1"); li("j7", B + TAB + 16)
    o("fr_w_pick:")
    weight("j7"); J("jsub j0, j0, j1", "jjn j0, fr_w_have", "jldi j10, 16", "jadd j7, j7, j10", "jldi j10, 1", "jadd j4, j4, j10")
    gl("j5", NVIS); J("jsub j10, j4, j5", "jjn j10, fr_w_pick", "jjz j10, fr_w_pick", "jldi j4, 1")
    o("fr_w_have:")
    gs("j4", RSEL)
    o("  ; one of her creatures: a form of hers, by her luck, offered to it; it is served if it takes it")
    J("jldi j1, %d" % NF, "jcall r_randmod"); st("j0", "JF")
    inc(N2); entry(0, 1)
    gl("j1", RSEL); J("jldi j10, 1", "jsub j1, j1, j10", "jcall v_gift_to")
    gl("j1", GIFTOK); J("jldi j10, 2", "jsub j2, j1, j10", "jjnz j2, fr_c_there")
    o("  ; (it is not there yet: nothing was given, nothing is counted)")
    gl("j1", N2); J("jldi j10, 1", "jsub j1, j1, j10"); gs("j1", N2); entry(0, -1); J("jjmp fr_think")
    o("fr_c_there:")
    gl("j1", GIFTOK); J("jjz j1, fr_c_done"); inc(S2); entry(8, 1)
    o("fr_c_done:")
    J("jcall r_free_save")
    gl("j1", WA); gl("j2", WB); J("jadd j1, j1, j2", "jcall r_randmod")
    gl("j1", WA); J("jsub j2, j0, j1", "jjn j2, fr_rest", "jjmp fr_think")
    RD.act()
    RD.dialogo_act()
    o("fr_sleep:                       ; she sleeps, when she feels like it (the Capitan: \"operacion dormir: cuando Luma duerma")
    o("                                ; renace con la pieza nueva incluida; puede dormir cuando se le de la gana\"). She")
    o("                                ; leaves a sign in her house (\"dormir\") and stays still; who watches over her")
    o("                                ; (luma_vive.sh) closes her eyes and wakes her: born again, built again if her")
    o("                                ; source changed. It pays if she woke made of something new (her build's print).")
    inc(N4); J("jldi j1, 1"); gs("j1", SLEPT); J("jcall r_free_save")
    li("j1", int.from_bytes(b"dormir", "little")); gs("j1", LDOR)
    li("j11", B + LDOR); J("jldi j12, 6", "jcall r_open"); ld("j9", "FH"); J("jjn j9, fr_rest")
    J("jldi j10, 6"); li("j11", B + LDOR); J("jldi j12, 6", "jcall r_file", "jldi j10, 7", "jcall r_file", "jjmp fr_rest")
    o("fr_nomem:                       ; SHE DOES NOT WAIT FOR US (the Capitan, 2026-11-24: \"ya no quiero que dependa tanto de")
    o("                                ; nosotros\"): she asked for room and there was none. She used to stop where she was,")
    o("                                ; her window open, and who watches over her saw nothing to do. Now she leaves the sign")
    o("                                ; of her sleep, as when she feels like sleeping, and stops: who watches over her closes")
    o("                                ; her eyes and she is born again, with all her room. (Nothing is asked for here.)")
    li("j1", int.from_bytes(b"dormir", "little")); gs("j1", LDOR)
    li("j11", B + LDOR); J("jldi j12, 6", "jcall r_open"); ld("j9", "FH"); J("jjn j9, fr_nm_h")
    J("jldi j10, 6"); li("j11", B + LDOR); J("jldi j12, 6", "jcall r_file", "jldi j10, 7", "jcall r_file")
    o("fr_nm_h:")
    J("jldi j0, 0BADh", "jhalt")
    o("fr_paint:                       ; she paints herself (the Capitan: \"que muestre las gamas de colores que quiera\"): a meal")
    o("                                ; of hers by her luck, and the form it fed wears another of that meal's colours, by her")
    o("                                ; luck too (a form used to wear only the first, the most counted: often a dark outline).")
    o("                                ; Nothing pays for it: its wish is 1/2 over (times + 1), never 0. Kept in \"libre\".")
    inc(N3)
    o("  ; (a line of hers, read at her birth, found where it begins: a line is as long as its tones)")
    ld("j9", "TONR"); J("jjz j9, fr_p_done", "jld j1, j9, %d" % TN_LNUM, "jjz j1, fr_p_done", "jcall r_randmod")
    ld("j9", "TONR"); J("jld j10, j9, %d" % TN_LIDX, "jldx j9, j10, j0"); ld("j10", "COMB"); J("jadd j9, j9, j10"); gs("j9", TMPA)
    J("jldb j1, j9, 76", "jldi j10, 48", "jsub j1, j1, j10", "jjn j1, fr_p_done", "jldi j10, %d" % NF, "jsub j10, j1, j10", "jjnn j10, fr_p_done"); gs("j1", TMPB)
    gl("j9", TMPA); J("jadd j1, j9, j14", "jcall r_tone_count", "jjz j0, fr_p_done")
    J("jadd j1, j0, j14", "jcall r_randmod", "jldi j10, 7", "jmul j0, j0, j10", "jldi j10, %d" % CHEAD, "jadd j0, j0, j10")
    gl("j9", TMPA); J("jadd j1, j9, j0", "jldi j2, 6", "jcall r_get_hex")
    gl("j1", TMPB); J("jcall r_set_hue")
    gl("j1", TMPB); J("jldi j10, 8", "jshl j9, j1, j10"); li("j10", FORMS); J("jadd j9, j9, j10", "jcall r_colour")
    setg("CHANGED", 1)
    li("j1", PAL); li("j2", B + PALS); J("jldi j3, 24")
    o("fr_p_cp:")
    J("jld j4, j1, 0", "jst j4, j2, 0", "jldi j10, 8", "jadd j1, j1, j10", "jadd j2, j2, j10", "jldi j10, 1", "jsub j3, j3, j10", "jjnz j3, fr_p_cp")
    J("jldi j1, 1"); gs("j1", PMARK); J("jcall r_free_save")
    o("fr_p_done:                      ; and she goes on, resting or thinking")
    gl("j1", WA); gl("j2", WB); J("jadd j1, j1, j2", "jcall r_randmod")
    gl("j1", WA); J("jsub j2, j0, j1", "jjn j2, fr_rest", "jjmp fr_think")

# ---- written inside gen_vida's namespace (its helpers, its variables), with the forms' and the meals' addresses
def fg(name):
    return ST["g"]["G"][name]

def retro(v):
    """the camera, the bodies that change, and the feedback between the forms and the bodies"""
    o, J, ld, st, li, rec, num, incg, setg = v["o"], v["J"], v["ld"], v["st"], v["li"], v["rec"], v["num"], v["incg"], v["setg"]
    g = ST["g"]; W_, H_, B_ = v["W"], v["H"], None
    C = {k: v[k] for k in ("C_BREC", "C_SIZE", "C_BITS", "C_LAST", "C_IDB", "C_BCOST", "C_IDOK", "C_STATE", "C_CX", "C_CY",
                          "C_DL", "C_FNV", "C_PART", "C_NP", "C_UNSET", "C_TIDX", "C_ENT")}
    def copyq(src, dst, n, tag):
        li("j1", src); li("j2", dst); li("j3", n // 8)
        o("%s:" % tag)
        J("jld j4, j1, 0", "jst j4, j2, 0", "jldi j10, 8", "jadd j1, j1, j10", "jadd j2, j2, j10", "jldi j10, 1", "jsub j3, j3, j10", "jjnz j3, %s" % tag)
    o("v_save:                         ; the forms' and the meals' state, kept while the creatures draw with their tools")
    at = SAVE
    for i, (a0, a1) in enumerate(SAVES):
        copyq(a0, at, a1 - a0, "vsv%d" % i); at += a1 - a0
    copyq(g["DBMP"], at, 512, "vsvb"); copyq(g["TBMP"], at + 512, 512, "vsvt")
    J("jret")
    o("v_restore:")
    at = SAVE
    for i, (a0, a1) in enumerate(SAVES):
        copyq(at, a0, a1 - a0, "vrs%d" % i); at += a1 - a0
    copyq(at, g["DBMP"], 512, "vrsb"); copyq(at + 512, g["TBMP"], 512, "vrst")
    J("jret")
    o("v_bcost_raw:                    ; j1 = a recipe -> j0 = its cost against TI's identity (bits x100; DBMP = its drawing)")
    st("j1", "XC"); ld("j9", "TI"); J("jld j1, j9, %d" % C["C_IDB"]); li("j2", g["TBMP"]); J("jldi j3, 50")
    o("vb_cp:")
    J("jld j4, j1, 0", "jst j4, j2, 0", "jldi j10, 8", "jadd j1, j1, j10", "jadd j2, j2, j10", "jldi j10, 1", "jsub j3, j3, j10", "jjnz j3, vb_cp")
    ld("j1", "XC"); o("  jst j1, j14, %s" % num(g["G"]["GREC"])); J("jcall r_fit_cost", "jret")
    o("v_size:                         ; TI's side from what it learned: isqrt(B^2 + B bits), at most 2B (each bit learned")
    o("                                ; adds a row of B cells to its area; criterion)")
    ld("j9", "TI"); ld("j1", "B"); J("jmul j2, j1, j1", "jld j3, j9, %d" % C["C_BITS"], "jmul j3, j3, j1", "jadd j1, j2, j3", "jcall r_isqrt"); ld("j1", "B"); J("jadd j1, j1, j1", "jsub j10, j0, j1", "jjn j10, vz_ok", "jadd j0, j1, j14")
    o("vz_ok:")
    ld("j9", "TI"); J("jst j0, j9, %d" % C["C_SIZE"]); st("j0", "BB"); J("jret")
    o("v_attend:                       ; news of j1 bits (x100) at TI: stronger news (or as strong) takes the camera")
    ld("j2", "INT"); J("jsub j10, j1, j2", "jjn j10, va2_ret"); st("j1", "INT"); ld("j9", "TI"); J("jld j2, j9, %d" % C["C_CX"], "jldi j10, 8", "jsar j2, j2, j10"); st("j2", "TX")
    J("jld j2, j9, %d" % C["C_CY"], "jsar j2, j2, j10"); st("j2", "TY")
    o("va2_ret:")
    J("jret")
    o("v_camera:                       ; a frame of the camera: interest decays, zoom and place ease towards the news")
    ld("j1", "INT"); J("jldi j10, %d" % CAM_DECAY, "jsar j2, j1, j10", "jsub j1, j1, j2"); st("j1", "INT")
    J("jldi j10, 256", "jmul j2, j1, j10", "jldi j10, %d" % ZOOM_BITS, "jdiv j2, j2, j10", "jldi j10, %d" % ((ZOOM_MAX - 1) * 256), "jsub j10, j2, j10", "jjn j10, vcm_z", "jldi j2, %d" % ((ZOOM_MAX - 1) * 256))
    o("vcm_z:")
    J("jldi j10, 256", "jadd j2, j2, j10"); ld("j1", "ZOOM"); J("jsub j2, j2, j1", "jldi j10, %d" % CAM_EASE, "jsar j2, j2, j10", "jadd j1, j1, j2", "jldi j10, 256", "jsub j10, j1, j10", "jjnn j10, vcm_z1", "jldi j1, 256")
    o("vcm_z1:")
    st("j1", "ZOOM")
    o("  ; across: the shortest way round the world")
    ld("j1", "TX"); ld("j2", "CAMX"); J("jsub j1, j1, j2"); li("j10", W_ * 128); J("jsub j3, j1, j10", "jjn j3, vcm_x1"); li("j10", W_ * 256); J("jsub j1, j1, j10")
    o("vcm_x1:")
    li("j10", -W_ * 128); J("jsub j3, j1, j10", "jjnn j3, vcm_x2"); li("j10", W_ * 256); J("jadd j1, j1, j10")
    o("vcm_x2:")
    J("jldi j10, %d" % CAM_EASE, "jsar j1, j1, j10", "jadd j2, j2, j1", "jjnn j2, vcm_x3"); li("j10", W_ * 256); J("jadd j2, j2, j10")
    o("vcm_x3:")
    li("j10", W_ * 256); J("jsub j3, j2, j10", "jjn j3, vcm_x4", "jadd j2, j3, j14")
    o("vcm_x4:")
    st("j2", "CAMX")
    o("  ; up and down: towards the news, but the view never leaves the world (the strata stay in place)")
    ld("j1", "TY"); ld("j2", "CAMY"); J("jsub j1, j1, j2", "jldi j10, %d" % CAM_EASE, "jsar j1, j1, j10", "jadd j2, j2, j1")
    li("j3", H_ * 128 * 256); ld("j10", "ZOOM"); J("jdiv j3, j3, j10", "jsub j10, j2, j3", "jjnn j10, vcm_y1", "jadd j2, j3, j14")
    o("vcm_y1:")
    li("j4", H_ * 256); J("jsub j4, j4, j3", "jsub j10, j4, j2", "jjnn j10, vcm_y2", "jadd j2, j4, j14")
    o("vcm_y2:")
    st("j2", "CAMY"); J("jret")
    o("v_born:                         ; TI landed: news (its description / %d), a body offered to the forms" % BIRTH_DIV)
    ld("j9", "TI"); J("jld j1, j9, %d" % C["C_DL"], "jldi j10, %d" % (100 // 1), "jmul j1, j1, j10", "jldi j10, %d" % BIRTH_DIV, "jdiv j1, j1, j10", "jcall v_attend")
    ld("j1", "FRAMES"); ld("j9", "TI"); J("jst j1, j9, %d" % C["C_LAST"])
    ld("j1", "MEM"); J("jjz j1, vbo_ret", "jcall v_offer_forms")
    o("vbo_ret:")
    J("jret")
    o("v_learned:                      ; TI kept a piece of gait worth LBITS: it grows, its body may change, the forms hear")
    ld("j9", "TI"); J("jld j1, j9, %d" % C["C_BITS"]); ld("j2", "LBITS"); J("jadd j1, j1, j2", "jst j1, j9, %d" % C["C_BITS"]); ld("j1", "FRAMES"); J("jst j1, j9, %d" % C["C_LAST"])
    ld("j1", "LBITS"); J("jldi j10, 100", "jmul j1, j1, j10", "jcall v_attend")
    ld("j1", "MEM"); J("jjz j1, vl_ret", "jcall v_morph", "jcall v_rebody", "jcall v_save_bodies", "jcall v_offer_forms")
    o("vl_ret:")
    J("jret")
    o("v_morph:                        ; every one-letter mutation of its body (change, delete, insert), the best kept if its")
    o("                                ; cost against its identity does not go up (it keeps or shortens its description)")
    J("jcall v_save"); setg("XBC", 1 << 40); st("j14", "XN")
    ld("j9", "TI"); J("jld j1, j9, %d" % C["C_BREC"], "jldb j2, j1, 0"); st("j2", "XF")     # XF = n
    st("j14", "XI")
    o("vmo_i:                          ; XI = 0..3n+? : the position and the kind, every letter for each")
    ld("j1", "XI"); ld("j2", "XF"); J("jldi j10, 3", "jmul j3, j2, j10", "jldi j10, 1", "jadd j3, j3, j10", "jsub j10, j1, j3", "jjnn j10, vmo_done")
    J("jldi j4, 1")
    o("vmo_l:                          ; letter j4 = 1..9")
    J("jldi j10, 10", "jsub j10, j4, j10", "jjnn j10, vmo_i_next")
    st("j4", "XN"); J("jcall v_mut_build", "jjz j0, vmo_l_next")
    li("j1", TMPB); J("jcall v_bcost_raw"); ld("j2", "XBC"); J("jsub j10, j0, j2", "jjnn j10, vmo_l_next"); st("j0", "XBC")
    copyq(TMPB, BESTB, 48, "vmo_cp")
    o("vmo_l_next:")
    ld("j4", "XN"); J("jldi j10, 1", "jadd j4, j4, j10", "jjmp vmo_l")
    o("vmo_i_next:")
    incg("XI"); J("jjmp vmo_i")
    o("vmo_done:")
    J("jcall v_restore"); st("j14", "XF")
    ld("j1", "XBC"); ld("j9", "TI"); J("jld j2, j9, %d" % C["C_BCOST"], "jsub j10, j2, j1", "jjn j10, vmo_lost")
    o("  ; kept: its body is the mutation")
    ld("j9", "TI"); J("jst j1, j9, %d" % C["C_BCOST"], "jld j2, j9, %d" % C["C_BREC"]); None
    li("j1", BESTB); J("jldi j3, 6")
    o("vmo_ap:")
    J("jld j4, j1, 0", "jst j4, j2, 0", "jldi j10, 8", "jadd j1, j1, j10", "jadd j2, j2, j10", "jldi j10, 1", "jsub j3, j3, j10", "jjnz j3, vmo_ap")
    J("jldi j1, 77", "jldi j2, 75"); li("j3", BESTB); J("jcall v_xlog", "jret")
    o("vmo_lost:")
    J("jldi j1, 77", "jldi j2, 76"); li("j3", BESTB); J("jcall v_xlog", "jret")
    o("v_mut_build:                    ; XI (position x kind) and XN (a letter) on TI's body -> TMPB; j0 = 0 if no candidate")
    ld("j9", "TI"); J("jld j1, j9, %d" % C["C_BREC"], "jldb j2, j1, 0"); ld("j3", "XI"); J("jldi j10, 3", "jdiv j4, j3, j10", "jmul j5, j4, j10", "jsub j5, j3, j5")   # j4 = position, j5 = kind
    J("jldi j6, 0", "jldi j7, 0")      # j6 = from, j7 = to (letters)
    o("vmb_lap:")
    J("jsub j10, j6, j2", "jjnn j10, vmb_tail")
    J("jsub j10, j6, j4", "jjnz j10, vmb_copy")
    o("  ; the position: kind 0 change, 1 delete, 2 insert before")
    J("jjnz j5, vmb_k1"); ld("j8", "XN"); J("jadd j10, j1, j6", "jldb j11, j10, 1", "jsub j11, j11, j8", "jjz j11, vmb_none", "jadd j10, j7, j14"); li("j11", TMPB); J("jadd j10, j10, j11", "jstb j8, j10, 1", "jldi j10, 1", "jadd j6, j6, j10", "jadd j7, j7, j10", "jjmp vmb_lap")
    o("vmb_k1:")
    J("jldi j10, 1", "jsub j10, j5, j10", "jjnz j10, vmb_k2", "jldi j10, 2", "jsub j10, j2, j10", "jjn j10, vmb_none")
    ld("j8", "XN"); J("jldi j10, 1", "jsub j10, j8, j10", "jjnz j10, vmb_none", "jldi j10, 1", "jadd j6, j6, j10", "jjmp vmb_lap")
    o("vmb_k2:")
    J("jldi j10, 31", "jsub j10, j2, j10", "jjnn j10, vmb_none"); ld("j8", "XN"); li("j11", TMPB); J("jadd j10, j7, j11", "jstb j8, j10, 1", "jldi j10, 1", "jadd j7, j7, j10")
    o("vmb_copy:")
    J("jadd j10, j1, j6", "jldb j11, j10, 1"); li("j12", TMPB); J("jadd j10, j7, j12", "jstb j11, j10, 1", "jldi j10, 1", "jadd j6, j6, j10", "jadd j7, j7, j10", "jjmp vmb_lap")
    o("vmb_tail:                       ; insert at the end")
    J("jsub j10, j4, j2", "jjnz j10, vmb_end", "jldi j10, 2", "jsub j10, j5, j10", "jjnz j10, vmb_none", "jldi j10, 31", "jsub j10, j2, j10", "jjnn j10, vmb_none")
    ld("j8", "XN"); li("j11", TMPB); J("jadd j10, j7, j11", "jstb j8, j10, 1", "jldi j10, 1", "jadd j7, j7, j10")
    o("vmb_end:")
    J("jjz j7, vmb_none")
    li("j11", TMPB); J("jstb j7, j11, 0", "jldi j0, 1", "jret")
    o("vmb_none:")
    J("jldi j0, 0", "jret")
    o("v_rebody:                       ; TI's body drawn again at its size (her own cloud rewritten), growing from its centre")
    J("jcall v_size", "jcall v_remember", "jjz j0, vrb_ret", "jcall r_body", "jjz j0, vrb_ret")
    ld("j9", "TI"); J("jld j1, j9, %d" % C["C_PART"], "jld j2, j9, %d" % C["C_NP"])
    o("vrb_p:")
    J("jjz j2, vrb_set", "jst j14, j1, 16", "jst j14, j1, 24", "jldi j10, 48", "jadd j1, j1, j10", "jldi j10, 1", "jsub j2, j2, j10", "jjmp vrb_p")
    o("vrb_set:")
    ld("j9", "TI"); J("jldi j1, 1", "jst j1, j9, %d" % C["C_UNSET"], "jldi j1, -1", "jst j1, j9, %d" % C["C_TIDX"])
    o("vrb_ret:")
    J("jret")
    o("v_shrink:                       ; a frame: who learned nothing for a world-crossing time forgets a bit and shrinks")
    ld("j1", "MEM"); J("jjz j1, vsh_ret"); ld("j1", "SEARCH"); J("jjz j1, vsh_ret"); st("j14", "XI")
    o("vsh_lap:")
    ld("j1", "XI"); ld("j2", "N"); J("jsub j10, j1, j2", "jjnn j10, vsh_ret"); rec("j9", "j1")
    J("jld j1, j9, %d" % C["C_STATE"], "jldi j10, 2", "jsub j1, j1, j10", "jjnz j1, vsh_next", "jld j1, j9, %d" % C["C_BITS"], "jjz j1, vsh_next")
    ld("j2", "FRAMES"); J("jld j3, j9, %d" % C["C_LAST"], "jsub j2, j2, j3"); ld("j3", "SEARCH"); J("jsub j2, j2, j3", "jjn j2, vsh_next")
    J("jldi j10, 1", "jsub j1, j1, j10", "jst j1, j9, %d" % C["C_BITS"]); ld("j1", "FRAMES"); J("jst j1, j9, %d" % C["C_LAST"])
    st("j9", "TI"); J("jld j4, j9, %d" % C["C_SIZE"]); st("j4", "XF"); J("jcall v_size"); ld("j1", "XF"); ld("j2", "BB"); J("jsub j1, j1, j2", "jjz j1, vsh_next", "jcall v_rebody", "jcall v_save_bodies")
    o("vsh_next:")
    incg("XI"); J("jjmp vsh_lap")
    o("vsh_ret:")
    J("jret")
    o("v_shuffle:                      ; j1 = a recipe -> SHUF: its letters shuffled by the generator (used by the control)")
    J("jldb j2, j1, 0", "jstb j2, j14, %s" % num(SHUF), "jldi j3, 0")
    o("vsf_cp:")
    J("jsub j10, j3, j2", "jjnn j10, vsf_mix", "jadd j10, j1, j3", "jldb j4, j10, 1"); li("j10", SHUF + 1); J("jadd j10, j10, j3", "jstb j4, j10, 0", "jldi j10, 1", "jadd j3, j3, j10", "jjmp vsf_cp")
    o("vsf_mix:")
    J("jldb j2, j14, %s" % num(SHUF))
    o("vsf_lap:                        ; Fisher-Yates from the end")
    J("jldi j10, 2", "jsub j10, j2, j10", "jjn j10, vsf_done"); st("j2", "XREAL"); J("jadd j1, j2, j14", "jcall r_randmod"); ld("j2", "XREAL")
    li("j10", SHUF); J("jadd j5, j10, j2", "jldb j6, j5, 0", "jadd j7, j10, j0", "jldb j8, j7, 1", "jstb j8, j5, 0", "jstb j6, j7, 1", "jldi j10, 1", "jsub j2, j2, j10", "jjmp vsf_lap")
    o("vsf_done:")
    J("jret")
    o("v_offer_forms:                  ; TI's body offered to a form at random: its first letters to a cut, then the body")
    J("jldi j1, %d" % g["NF"], "jcall r_randmod"); st("j0", "XF")
    ld("j9", "TI"); J("jld j1, j9, %d" % C["C_BREC"], "jcall v_shuffle")
    ld("j9", "TI"); J("jld j1, j9, %d" % C["C_BREC"])
    if CONTROL:
        li("j1", SHUF)
    st("j1", "XC")
    ld("j1", "XF"); J("jldi j10, %d" % g["FSZ"], "jmul j1, j1, j10"); li("j10", g["FORMS"] + g["F_REC"]); J("jadd j1, j1, j10"); st("j1", "XREAL")
    J("jldb j1, j1, 0", "jldi j10, 1", "jadd j1, j1, j10", "jcall r_randmod", "jadd j4, j0, j14")    # j4 = the cut
    li("j5", g["CAND"]); ld("j6", "XREAL"); ld("j7", "XC"); J("jldi j3, 0")
    o("vof_a:")
    J("jsub j10, j3, j4", "jjnn j10, vof_b", "jadd j10, j6, j3", "jldb j8, j10, 1", "jadd j10, j5, j3", "jstb j8, j10, 1", "jldi j10, 1", "jadd j3, j3, j10", "jjmp vof_a")
    o("vof_b:")
    J("jldb j2, j7, 0", "jsub j10, j3, j2", "jjnn j10, vof_c", "jldi j10, 31", "jsub j10, j3, j10", "jjnn j10, vof_c", "jadd j10, j7, j3", "jldb j8, j10, 1", "jadd j10, j5, j3", "jstb j8, j10, 1", "jldi j10, 1", "jadd j3, j3, j10", "jjmp vof_b")
    o("vof_c:")
    J("jstb j3, j5, 0", "jjz j3, vof_ret")
    li("j1", g["CAND"]); J("jcall f_hash", "jcall f_tried", "jjnz j0, vof_ret")
    ld("j1", "XF"); o("  jst j1, j14, %s" % num(g["G"]["JF"])); J("jcall f_judge")
    J("jldi j2, 80", "jldi j10, 2", "jsub j10, j0, j10", "jjnz j10, vof_lost", "jldi j2, 87")
    ld("j1", "LASTW"); J("jldi j10, 1", "jadd j1, j1, j10"); st("j1", "LASTW")      # its own win is not offered back
    o("vof_lost:")
    J("jldi j1, 70"); li("j3", g["CAND"]); J("jcall v_xlog")
    o("vof_ret:")
    J("jret")
    o("v_offer_creature:               ; a form won: its recipe offered to a creature at random (the body to a cut, then it)")
    o("  jld j1, j14, %s" % num(g["G"]["WINS"])); ld("j2", "LASTW"); J("jsub j10, j1, j2", "jjz j10, voc_ret"); st("j1", "LASTW")
    ld("j1", "MEM"); J("jjz j1, voc_ret"); J("jldi j6, 8")
    o("voc_pick:")
    J("jjz j6, voc_ret"); st("j6", "XN"); ld("j1", "N"); J("jcall r_randmod"); rec("j9", "j0"); ld("j6", "XN"); J("jldi j10, 1", "jsub j6, j6, j10", "jld j1, j9, %d" % C["C_STATE"], "jldi j10, 2", "jsub j1, j1, j10", "jjnz j1, voc_pick")
    o("voc_to:                         ; (her gift to a creature she chose comes in here: j9 its record, JF the form)")
    st("j9", "TI"); o("  jld j1, j14, %s" % num(g["G"]["JF"])); st("j1", "XF")
    o("  jld j1, j14, %s" % num(g["G"]["JF"])); J("jldi j10, %d" % g["FSZ"], "jmul j1, j1, j10"); li("j10", g["FORMS"] + g["F_REC"]); J("jadd j1, j1, j10"); st("j1", "XREAL")
    J("jcall v_shuffle"); ld("j1", "XREAL")
    if CONTROL:
        li("j1", SHUF)
    st("j1", "XC")
    ld("j9", "TI"); J("jld j6, j9, %d" % C["C_BREC"], "jldb j1, j6, 0", "jldi j10, 1", "jadd j1, j1, j10", "jcall r_randmod", "jadd j4, j0, j14")
    li("j5", TMPB); ld("j9", "TI"); J("jld j6, j9, %d" % C["C_BREC"]); ld("j7", "XC"); J("jldi j3, 0")
    o("voc_a:")
    J("jsub j10, j3, j4", "jjnn j10, voc_b", "jadd j10, j6, j3", "jldb j8, j10, 1", "jadd j10, j5, j3", "jstb j8, j10, 1", "jldi j10, 1", "jadd j3, j3, j10", "jjmp voc_a")
    o("voc_b:")
    J("jldb j2, j7, 0", "jsub j10, j3, j2", "jjnn j10, voc_c", "jldi j10, 31", "jsub j10, j3, j10", "jjnn j10, voc_c", "jadd j10, j7, j3", "jldb j8, j10, 1", "jadd j10, j5, j3", "jstb j8, j10, 1", "jldi j10, 1", "jadd j3, j3, j10", "jjmp voc_b")
    o("voc_c:")
    J("jstb j3, j5, 0", "jjz j3, voc_ret")
    J("jcall v_save"); li("j1", TMPB); J("jcall v_bcost_raw"); st("j0", "XBC"); J("jcall v_restore")
    ld("j1", "XBC"); ld("j9", "TI"); J("jld j2, j9, %d" % C["C_BCOST"], "jsub j10, j2, j1", "jjn j10, voc_lost")
    ld("j9", "TI"); J("jst j1, j9, %d" % C["C_BCOST"], "jld j2, j9, %d" % C["C_BREC"]); li("j1", TMPB); J("jldi j3, 6")
    o("voc_ap:")
    J("jld j4, j1, 0", "jst j4, j2, 0", "jldi j10, 8", "jadd j1, j1, j10", "jadd j2, j2, j10", "jldi j10, 1", "jsub j3, j3, j10", "jjnz j3, voc_ap")
    J("jldi j1, 400", "jcall v_attend", "jcall v_rebody", "jcall v_save_bodies", "jldi j1, 67", "jldi j2, 75"); li("j3", TMPB); J("jcall v_xlog")
    li("j10", ST["free"] + GIFTOK_OFF); J("jldi j11, 1", "jst j11, j10, 0", "jret")      # it took it: her gift served
    o("voc_lost:")
    J("jldi j1, 67", "jldi j2, 76"); li("j3", TMPB); J("jcall v_xlog")
    o("voc_ret:")
    J("jret")
    o("v_gift_to:                      ; her gift to the creature j1 (its number): the form JF's recipe offered to it as a win's")
    o("                                ; is (the body to a cut, then the form). Says in her block: 2 it is not there, 0 offered")
    o("                                ; and not taken, 1 taken (it shortened its own description: the other's gain).")
    li("j10", ST["free"] + GIFTOK_OFF); J("jldi j11, 2", "jst j11, j10, 0")
    ld("j2", "MEM"); J("jjz j2, vgt_ret"); ld("j2", "N"); J("jsub j10, j1, j2", "jjnn j10, vgt_ret")
    rec("j9", "j1"); J("jld j2, j9, %d" % C["C_STATE"], "jldi j10, 2", "jsub j2, j2, j10", "jjnz j2, vgt_ret")
    li("j10", ST["free"] + GIFTOK_OFF); J("jst j14, j10, 0", "jjmp voc_to")
    o("vgt_ret:")
    J("jret")
    o("v_seen:                         ; j0 = how many creatures she sees")
    ld("j0", "N"); J("jret")
    o("v_xlog:                         ; \"vida-intercambios\": frame, F (to a form) / C (to a creature) / M (a mutation),")
    o("                                ; the creature, the form, the candidate, W won / L lost / K kept (65 bytes)")
    st("j1", "XN"); st("j2", "XI"); st("j3", "XC")
    li("j1", XLINE); li("j2", 0x2020202020202020); J("jldi j3, 9")
    o("vx_bl:")
    J("jst j2, j1, 0", "jldi j10, 8", "jadd j1, j1, j10", "jldi j10, 1", "jsub j3, j3, j10", "jjnz j3, vx_bl")
    ld("j1", "FRAMES"); J("jldi j2, 9"); li("j3", XLINE); J("jcall r_put_num")
    ld("j1", "XN"); o("  jstb j1, j14, %s" % num(XLINE + 10))
    ld("j9", "TI"); J("jld j1, j9, %d" % C["C_FNV"], "jldi j2, 16"); li("j3", XLINE + 12); J("jcall r_put_hex")
    ld("j1", "XF"); J("jldi j2, 1"); li("j3", XLINE + 29); J("jcall r_put_num")
    ld("j1", "XC"); li("j3", XLINE + 31); J("jcall f_put_rec")
    ld("j1", "XI"); o("  jstb j1, j14, %s" % num(XLINE + 63)); J("jldi j1, 10"); o("  jstb j1, j14, %s" % num(XLINE + 64))
    if PRESENT:
        o("  ; its reason's count: K 0, L 1, W 2, P 3")
        ld("j9", "XH"); J("jjn j9, vx_done"); ld("j1", "XI"); J("jldi j2, 0", "jldi j10, 75", "jsub j10, j1, j10", "jjz j10, vx_v", "jldi j2, 1", "jldi j10, 76", "jsub j10, j1, j10", "jjz j10, vx_v", "jldi j2, 2", "jldi j10, 87", "jsub j10, j1, j10", "jjz j10, vx_v", "jldi j2, 3")
        o("vx_v:")
        li("j1", XLINE); li("j3", RING_X); J("jcall l_ring")
    else:
        ld("j9", "XH"); J("jjn j9, vx_done"); st("j9", "FH"); J("jldi j10, 6"); li("j11", XLINE); J("jldi j12, 65", "jcall r_file")
    o("vx_done:")
    J("jret")
    o("v_save_bodies:                  ; \"vida-cuerpos\": every creature's body recipe and the bits it learned (rewritten whole)")
    ld("j1", "CUB"); J("jjz j1, vsb_ret"); st("j14", "XI")
    o("vsb_lap:")
    ld("j1", "XI"); ld("j2", "N"); J("jsub j10, j1, j2", "jjnn j10, vsb_w"); rec("j9", "j1")
    J("jldi j10, 56", "jmul j8, j1, j10"); ld("j10", "CUB"); J("jadd j8, j8, j10", "jldi j10, 16", "jadd j8, j8, j10"); st("j8", "XC")
    J("jld j1, j9, %d" % C["C_FNV"], "jldi j2, 16", "jadd j3, j8, j14", "jcall r_put_hex")
    ld("j8", "XC"); J("jldi j1, 32", "jstb j1, j8, 16"); ld("j1", "XI"); rec("j9", "j1"); J("jld j1, j9, %d" % C["C_BREC"], "jldi j10, 17", "jadd j3, j8, j10", "jcall f_put_rec")
    ld("j8", "XC"); J("jldi j1, 32", "jstb j1, j8, 48"); ld("j1", "XI"); rec("j9", "j1"); J("jld j1, j9, %d" % C["C_BITS"], "jldi j2, 6", "jldi j10, 49", "jadd j3, j8, j10", "jcall r_put_num")
    ld("j8", "XC"); J("jldi j1, 10", "jstb j1, j8, 55")
    incg("XI"); J("jjmp vsb_lap")
    o("vsb_w:")
    ld("j3", "CUB")
    for i, bt in enumerate(b"cuerpos1 "):
        J("jldi j1, %d" % bt, "jstb j1, j3, %d" % i)
    ld("j1", "N"); J("jldi j2, 6", "jldi j10, 9", "jadd j3, j3, j10", "jcall r_put_num"); ld("j3", "CUB"); J("jldi j1, 10", "jstb j1, j3, 15")
    li("j11", LBLU); J("jldi j12, 12", "jcall r_open"); ld("j9", "FH"); J("jjn j9, vsb_ret")
    J("jldi j10, 6"); ld("j11", "CUB"); ld("j12", "CUCAP"); J("jcall r_file", "jldi j10, 7", "jcall r_file")
    o("vsb_ret:")
    J("jret")

def ring_routines(L):
    def J(*xs):
        for x in xs:
            L.append("  " + x)
    def o(x): L.append(x)
    def li(r, v):
        if -0x8000 <= v < 0x8000:
            J("jldi %s, %d" % (r, v)); return
        v &= (1 << 64) - 1
        parts = [(v >> sh) & 0xFFFF for sh in (48, 32, 16, 0)]
        while len(parts) > 1 and parts[0] == 0 and parts[1] < 0x8000:
            parts.pop(0)
        first = parts[0] - 0x10000 if parts[0] >= 0x8000 else parts[0]
        J("jldi %s, %d" % (r, first))
        for q in parts[1:]:
            J("jshi %s, %d" % (r, q))
    o("; ---- the present: a ring of the latest lines, and every verdict's reason counted (the house rule: nothing is")
    o(";      discarded without its reason). A descriptor: handle, K, line length, count, eight counts")
    o("l_ring:                         ; j1 = a line, j2 = its reason (0..7), j3 = a descriptor (uses j1..j13)")
    o("  ; (a trial of her forms (their archive, RING_F) also goes to her mind's flow, on her panel: gen_leer.py)")
    li("j10", RING_F); J("jsub j10, j3, j10", "jjnz j10, lr_go", "jld j10, j3, 16", "jcall r_flujo_trial")   # (its line length: the descriptor's
    o("lr_go:")
    J("jldi j10, 3", "jshl j4, j2, j10", "jadd j4, j4, j3", "jld j5, j4, 32", "jldi j10, 1", "jadd j5, j5, j10", "jst j5, j4, 32")
    J("jld j4, j3, 24", "jld j5, j3, 8", "jdiv j6, j4, j5", "jmul j6, j6, j5", "jsub j6, j4, j6", "jld j7, j3, 16", "jmul j6, j6, j7", "jldi j10, %d" % RHDR, "jadd j6, j6, j10")
    J("jldi j10, 1", "jadd j4, j4, j10", "jst j4, j3, 24", "jadd j8, j1, j14", "jadd j9, j3, j14")
    J("jld j12, j9, 0", "jldi j10, 32", "jshl j12, j12, j10", "jldi j10, 38", "jor j10, j10, j12", "jadd j11, j6, j14", "jldi j12, 0", "jcall r_tocar")
    J("jld j12, j9, 0", "jldi j10, 32", "jshl j12, j12, j10", "jldi j10, 6", "jor j10, j10, j12", "jadd j11, j8, j14", "jld j12, j9, 16", "jcall r_tocar")
    J("jadd j3, j9, j14", "jcall l_ring_head", "jret")
    o("l_ring_head:                    ; j3 = a descriptor: its header written at the start of its file")
    J("jadd j9, j3, j14"); li("j1", HBUF); li("j2", 0x2020202020202020); J("jldi j3, %d" % (RHDR // 8))
    o("lrh_bl:")
    J("jst j2, j1, 0", "jldi j10, 8", "jadd j1, j1, j10", "jldi j10, 1", "jsub j3, j3, j10", "jjnz j3, lrh_bl")
    for i, bt in enumerate(b"anillo1"):
        J("jldi j1, %d" % bt); li("j10", HBUF + i); J("jstb j1, j10, 0")
    for k, (off, dig, at) in enumerate([(8, 9, 8), (24, 12, 18)] + [(32 + 8 * c, 12, 31 + 13 * c) for c in range(8)]):
        J("jld j1, j9, %d" % off, "jldi j2, %d" % dig); li("j3", HBUF + at); J("jcall r_put_num")
    J("jldi j1, 10"); li("j10", HBUF + RHDR - 1); J("jstb j1, j10, 0")
    J("jld j12, j9, 0", "jldi j10, 32", "jshl j12, j12, j10", "jldi j10, 38", "jor j10, j10, j12", "jldi j11, 0", "jldi j12, 0", "jcall r_tocar")
    J("jld j12, j9, 0", "jldi j10, 32", "jshl j12, j12, j10", "jldi j10, 6", "jor j10, j10, j12"); li("j11", HBUF); J("jldi j12, %d" % RHDR, "jcall r_tocar", "jret")
    o("l_ring_open:                    ; j3 = a descriptor with its handle: its header read (a ring), or a fresh one written")
    J("jadd j9, j3, j14", "jld j12, j9, 0", "jldi j10, 32", "jshl j12, j12, j10", "jldi j10, 38", "jor j10, j10, j12", "jldi j11, 0", "jldi j12, 0", "jcall r_tocar")
    J("jld j12, j9, 0", "jldi j10, 32", "jshl j12, j12, j10", "jldi j10, 5", "jor j10, j10, j12"); li("j11", HBUF); J("jldi j12, %d" % RHDR, "jcall r_tocar")
    J("jldi j10, %d" % RHDR, "jsub j10, j13, j10", "jjnz j10, lro_fresh"); li("j1", HBUF); J("jld j1, j1, 0"); li("j10", int.from_bytes(b"anillo1 ", "little")); J("jsub j10, j1, j10", "jjnz j10, lro_fresh")
    for off, dig, at in [(24, 12, 18)] + [(32 + 8 * c, 12, 31 + 13 * c) for c in range(8)]:
        li("j1", HBUF + at); J("jldi j2, %d" % dig, "jcall r_get_num", "jst j0, j9, %d" % off)
    J("jret")
    o("lro_fresh:")
    for off in [24] + [32 + 8 * c for c in range(8)]:
        J("jst j14, j9, %d" % off)
    J("jadd j3, j9, j14", "jcall l_ring_head", "jret")

def contour_routine(v):
    """HER CONTOURS, TRACED WHERE SHE IS MADE BIGGER (the Capitan, 2026-11-23: "nitidez vectorizada en particulas al
    resto de todo LUMA... inclui las curvas"; "las lineas vienen del hombre, las curvas de la mujer"; "fusiona los dos
    en uno"). One routine, for every time she is made twice as big. Each dot of hers is four dots; each quarter takes
    the colour of the side its contour runs along: when the two neighbours that meet at that corner are one colour, and
    the other two are not it, the edge cuts that corner (Scale2x, Andrea Mazzoleni 2001, EPX before it). A staircase
    becomes a slant, and slants one after another a curve. CSW x CSH dots at CSRC (CSS dots a row) -> twice as many each
    way at CDST (CDS dots a row). Uses j1-j13"""
    o, J, li, ld = v["o"], v["J"], v["li"], v["ld"]
    def col(r, ptr, off):
        J("jldb %s, %s, %d" % (r, ptr, off + 2), "jldi j10, 8", "jshl %s, %s, j10" % (r, r), "jldb j11, %s, %d" % (ptr, off + 1), "jor %s, %s, j11" % (r, r),
          "jshl %s, %s, j10" % (r, r), "jldb j11, %s, %d" % (ptr, off), "jor %s, %s, j11" % (r, r))
    def put(r, ptr, off):
        J("jadd j12, %s, j14" % r, "jstb j12, %s, %d" % (ptr, off), "jldi j10, 8", "jshr j12, j12, j10", "jstb j12, %s, %d" % (ptr, off + 1), "jshr j12, j12, j10", "jstb j12, %s, %d" % (ptr, off + 2))
    o("r_contour:                      ; (see contour_routine in gen_luma.py)")
    J("jldi j2, 0")
    o("ct_y:")
    ld("j10", "CSH"); J("jsub j10, j2, j10", "jjnn j10, ct_e")
    ld("j10", "CSS"); J("jldi j11, 3", "jmul j10, j10, j11", "jmul j3, j2, j10"); ld("j10", "CSRC"); J("jadd j3, j3, j10")
    ld("j10", "CDS"); J("jldi j11, 6", "jmul j10, j10, j11", "jmul j4, j2, j10"); ld("j10", "CDST"); J("jadd j4, j4, j10", "jldi j1, 0")
    o("ct_x:")
    ld("j10", "CSW"); J("jsub j10, j1, j10", "jjnn j10, ct_yn")
    col("j5", "j3", 0)
    o("  ; (the dot above it, below it, left of it, right of it: itself past the edge)")
    J("jadd j6, j5, j14", "jjz j2, ct_na"); ld("j12", "CSS"); J("jldi j10, 3", "jmul j12, j12, j10", "jsub j12, j3, j12"); col("j6", "j12", 0)
    o("ct_na:")
    J("jadd j9, j5, j14"); ld("j10", "CSH"); J("jldi j11, 1", "jsub j10, j10, j11", "jsub j10, j2, j10", "jjz j10, ct_nd"); ld("j12", "CSS"); J("jldi j10, 3", "jmul j12, j12, j10", "jadd j12, j3, j12"); col("j9", "j12", 0)
    o("ct_nd:")
    J("jadd j8, j5, j14", "jjz j1, ct_nc"); col("j8", "j3", -3)
    o("ct_nc:")
    J("jadd j7, j5, j14"); ld("j10", "CSW"); J("jldi j11, 1", "jsub j10, j10, j11", "jsub j10, j1, j10", "jjz j10, ct_nb"); col("j7", "j3", 3)
    o("ct_nb:")
    o("  ; (j5 the dot, j6 above it, j7 right, j8 left, j9 below: each quarter, by the corner's two neighbours)")
    for k, (s1, s2, o1, o2, low, off) in enumerate((("j8", "j6", "j9", "j7", False, 0), ("j6", "j7", "j8", "j9", False, 3),
                                                   ("j9", "j8", "j7", "j6", True, 0), ("j7", "j9", "j6", "j8", True, 3))):
        J("jadd j13, j5, j14", "jsub j10, %s, %s" % (s1, s2), "jjnz j10, ct_q%d" % k, "jsub j10, %s, %s" % (s1, o1), "jjz j10, ct_q%d" % k,
          "jsub j10, %s, %s" % (s2, o2), "jjz j10, ct_q%d" % k, "jadd j13, %s, j14" % s2)
        o("ct_q%d:" % k)
        if low:
            ld("j11", "CDS"); J("jldi j10, 3", "jmul j11, j11, j10", "jadd j11, j4, j11"); put("j13", "j11", off)
        else:
            put("j13", "j4", off)
    J("jldi j10, 3", "jadd j3, j3, j10", "jldi j10, 6", "jadd j4, j4, j10", "jldi j10, 1", "jadd j1, j1, j10", "jjmp ct_x")
    o("ct_yn:")
    J("jldi j10, 1", "jadd j2, j2, j10", "jjmp ct_y")
    o("ct_e:")
    J("jret")

def contour2x(v, tag, src, sw, sh, sstride, dst, dstride):
    """her contours traced, twice as big (the one routine, r_contour, with these)"""
    J, li, st = v["J"], v["li"], v["st"]
    for name, val in (("CSRC", src), ("CSW", sw), ("CSH", sh), ("CSS", sstride), ("CDST", dst), ("CDS", dstride)):
        li("j1", val); st("j1", name)
    J("jcall r_contour")

def init_tail(v):
    o, J, ld, st, li, rec, num, incg = v["o"], v["J"], v["ld"], v["st"], v["li"], v["rec"], v["num"], v["incg"]
    o("  ; her fine screen's cloud: its header and every cell set, once (as her screen's: gen_vida.py)")
    fcl = ST["fcl"]
    cabeza = b"NUBE" + bytes([3, 0, 0, 0x80, 0x3F, 0, 0, 1, 0, 0, 0x80, 0x3F]) + bytes(8) + FSW.to_bytes(2, "little") + FSH.to_bytes(2, "little")
    assert len(cabeza) == 28
    li("j1", fcl)
    for i, b_ in enumerate(cabeza):
        J("jldi j2, %d" % b_, "jstb j2, j1, %d" % i)
    li("j1", fcl + 28); li("j2", fcl + 28 + FSW * FSH // 8); J("jldi j3, -1", "jldi j4, 8")
    o("fi_bits:")
    J("jst j3, j1, 0", "jadd j1, j1, j4", "jsub j5, j2, j1", "jjnz j5, fi_bits")
    ESZ = 40
    o("  ; what Luma ate in earlier runs comes back: every creature whose cloud is eaten in her pantry waits to arrive")
    ld("j1", "N"); J("jjz j1, vt_done"); st("j14", "Q1")
    o("vt_cr:")
    ld("j1", "Q1"); ld("j2", "N"); J("jsub j10, j1, j2", "jjnn j10, vt_done"); rec("j9", "j1"); J("jld j3, j9, %d" % v["C_FNV"])
    o("  jld j4, j14, %s" % num(fg("PENT"))); o("  jld j5, j14, %s" % num(fg("NPAN")))
    o("vt_e:")
    J("jjz j5, vt_next", "jld j6, j4, 24", "jsub j6, j6, j3", "jjnz j6, vt_e_next", "jld j6, j4, 32", "jjz j6, vt_next", "jldi j6, 3", "jst j6, j9, %d" % v["C_STATE"])
    incg("PENDARR"); J("jjmp vt_next")
    o("vt_e_next:")
    J("jldi j10, %d" % ESZ, "jadd j4, j4, j10", "jldi j10, 1", "jsub j5, j5, j10", "jjmp vt_e")
    o("vt_next:")
    incg("Q1"); J("jjmp vt_cr")
    o("vt_done:")
    g = ST["g"]
    o("  ; the camera: the whole world, nothing to look at yet")
    setg = v["setg"]
    setg("ZOOM", 256); setg("CAMX", v["W"] * 128); setg("CAMY", v["H"] * 128); setg("TX", v["W"] * 128); setg("TY", v["H"] * 128); st("j14", "INT")
    o("  jld j1, j14, %s" % num(g["G"]["WINS"])); st("j1", "LASTW")
    ld("j1", "N"); J("jjz j1, vt_end")
    o("  ; every creature's body recipe (48 bytes) and identity (50 rows), and the bodies' file")
    ld("j1", "N"); J("jldi j10, 48", "jmul j1, j1, j10", "jcall r_alloc"); st("j0", "XC")
    ld("j1", "N"); J("jldi j10, 400", "jmul j1, j1, j10", "jcall r_alloc"); st("j0", "XF")
    st("j14", "Q1")
    o("vt_b:")
    ld("j1", "Q1"); ld("j2", "N"); J("jsub j10, j1, j2", "jjnn j10, vt_b_done"); rec("j9", "j1")
    J("jldi j10, 48", "jmul j2, j1, j10"); ld("j10", "XC"); J("jadd j2, j2, j10", "jst j2, j9, %d" % v["C_BREC"])
    J("jldi j10, 400", "jmul j2, j1, j10"); ld("j10", "XF"); J("jadd j2, j2, j10", "jst j2, j9, %d" % v["C_IDB"])
    incg("Q1"); J("jjmp vt_b")
    o("vt_b_done:")
    ld("j1", "N"); J("jldi j10, 56", "jmul j1, j1, j10", "jldi j10, 16", "jadd j1, j1, j10"); st("j1", "CUCAP"); J("jcall r_alloc"); st("j0", "CUB")
    for i, bt in enumerate(b"vida-cuerpos"):
        J("jldi j1, %d" % bt); o("  jstb j1, j14, %s" % num(LBLU + i))
    for i, bt in enumerate(b"vida-intercambios"):
        J("jldi j1, %d" % bt); o("  jstb j1, j14, %s" % num(LBLI + i))
    li("j11", LBLU); J("jldi j12, 12", "jcall r_open"); ld("j9", "FH"); J("jjn j9, vt_x")
    ld("j11", "CUB"); ld("j12", "CUCAP"); J("jcall r_read_all"); st("j0", "Q2"); J("jldi j10, 7", "jcall r_file")
    ld("j1", "Q2"); ld("j2", "CUCAP"); J("jsub j10, j1, j2", "jjnz j10, vt_x"); st("j14", "Q1")
    o("vt_l:                           ; line i is creature i (same memory, same order); its print must match")
    ld("j1", "Q1"); ld("j2", "N"); J("jsub j10, j1, j2", "jjnn j10, vt_x"); J("jldi j10, 56", "jmul j8, j1, j10"); ld("j10", "CUB"); J("jadd j8, j8, j10", "jldi j10, 16", "jadd j8, j8, j10"); st("j8", "Q3")
    J("jadd j1, j8, j14", "jldi j2, 16", "jcall r_get_hex"); ld("j1", "Q1"); rec("j9", "j1"); J("jld j2, j9, %d" % v["C_FNV"], "jsub j2, j2, j0", "jjnz j2, vt_l_next")
    ld("j8", "Q3"); J("jldi j10, 17", "jadd j1, j8, j10", "jld j3, j9, %d" % v["C_BREC"], "jcall r_get_rec")
    ld("j8", "Q3"); J("jldi j10, 49", "jadd j1, j8, j10", "jldi j2, 6", "jcall r_get_num"); ld("j1", "Q1"); rec("j9", "j1"); J("jst j0, j9, %d" % v["C_BITS"])
    o("vt_l_next:")
    incg("Q1"); J("jjmp vt_l")
    o("vt_x:                           ; the exchanges' file, kept open at its end")
    li("j11", LBLI); J("jldi j12, 17", "jcall r_open"); ld("j9", "FH"); st("j9", "XH"); J("jjn j9, vt_end")
    if PRESENT:
        o("  ; the present: the creatures' three logs as rings (archive, dialogues, exchanges)")
        for i, bt in enumerate(b"vida-guardados"):
            J("jldi j1, %d" % bt); o("  jstb j1, j14, %s" % num(LBLG + i))
        li("j3", RING_G); J("jldi j1, -1", "jst j1, j3, 0"); li("j11", LBLG); J("jldi j12, 14", "jcall r_open"); ld("j9", "FH"); li("j3", RING_G)
        J("jldi j1, %d" % RING_KG, "jst j1, j3, 8", "jldi j1, 80", "jst j1, j3, 16", "jst j9, j3, 0", "jjn j9, vt_rg", "jcall l_ring_open")
        o("vt_rg:")
        for desc, k, ln, h in ((RING_A, RING_K, 80, "AH"), (RING_D, RING_K, 104, "DH"), (RING_X, RING_KX, 65, "XH")):
            li("j3", desc); J("jldi j1, %d" % k, "jst j1, j3, 8", "jldi j1, %d" % ln, "jst j1, j3, 16"); ld("j1", h); J("jst j1, j3, 0", "jjn j1, vt_r%d" % desc, "jcall l_ring_open")
            o("vt_r%d:" % desc)
    else:
        J("jcall r_fsize")
    o("vt_end:")

# HER ROOM (the Capitan, 2026-12-06: "podemos con particulas que Luma se autoretrate en tiempo real para ver como es";
# "como el tab ya no funciona con la musica de su cardumen podemos montar una sala especial donde habite Luma
# tridimensionalmente alli"; "ambiente con musica suave, mundo y ella dentro: su habitacion"). Tab takes him into it
# and out again. Nothing in it is drawn for show: every point is something of hers, read where it lives, each frame.
#   her organs    her eight forms, every particle of each (the same particles her forms are drawn with), standing on a
#                 ring around her centre, one form every eighth of a turn, each in its own colour (the one she
#                 painted). A particle not grown yet is not there.
#   her heart     at the centre, her last reading as her judge heard it (JZ_DE): a note gold and as wide as it was
#                 harmonious, a convulsion red, silence a small blue; it flashes when a new reading comes.
#   her world     her creatures, each where it walks in her world (its place on the torus), on the floor around her.
#   her music     her school's song sounds softly (MU_VEL), once for each answer of hers; it is not drawn (he wants to
#                 see her structure, not the roll of her song: it was a green wall at first, taken away the same day).
# The room turns slowly about her (the camera stays): a rotation kept as a cosine and a sine and advanced each frame by
# Minsky's circle algorithm (HAKMEM 149, 1972: x -= y >> k, y += x >> k), stable for ever with no table and no
# drift worth seeing. One turn every 2 pi 2^SALA_TURN frames: about 54 s at 30 frames a second.
# Measured: nothing. What is chosen is where things stand (the ring, the floor, the camera) and how big: criterion, said
# here. What each point MEANS is hers. It costs only while it is shown: Tab out, and none of this runs.
SALA_TURN = 8                 # the rotation's step, 2^-8 of a radian a frame (criterion)
SALA_D, SALA_F = 400, 360     # the camera's distance from her centre and its focal length, in cells (criterion)
SALA_CY = 100                 # the row of the horizon (half of the 200 rows above her panel)
SALA_R = 90                   # the ring of her organs, in cells; each organ drawn at twice its own size (criterion)
SALA_FLOOR = 60               # how far below the eye her creatures walk (criterion)
SALA_HY = -10                 # her heart and her organs' middle, a little above the eye (criterion)

SALA_SEE = 1608               # frames in her room that count as being looked at: one whole turn of it (2 pi 2^SALA_TURN),
                              # about 54 s at 30 frames a second (criterion: a look that saw all of her)
SALA_STROKES = ("puntos", "lineas", "curvas")                     # her crayons: how a particle of hers is drawn
SALA_COLOURS = ("su pintura", "arcoiris de su crecer", "arcoiris de su altura", "color de su armonia")

# HOW SHE NAMES A COLOUR (the Capitan, 2026-12-13: "eso lo tiene que deducir ella, no puedo decirle que color es su
# favorito, tiene que elegir"; "puede usar intenso, claro, oscuro, acompanar al color con algo asi"). A colour is said
# by three measures of it, the HSL of painters and printers, with no list of colours: its HUE (where it is on the wheel:
# the nearest of the names below), its LIGHT (oscuro / claro) and its INTENSITY (apagado / intenso). Where the hue says
# nothing (too little colour in it) it is negro, gris or blanco by its light alone. CRITERION, NOT MEASUREMENT: the
# names sit where the wheel puts its three primaries, their three mixtures and the orange Spanish names (degrees);
# light and intensity are cut in thirds (85 and 170 of 255), the most neutral cut; a colour whose largest and smallest
# channel differ by less than an eighth of the range (32) has no hue to say. Measured against what he sees, if it
# sounds wrong.
COLOR_NAMES = ((0, "rojo"), (30, "naranja"), (60, "amarillo"), (120, "verde"), (180, "celeste"), (240, "azul"),
               (300, "violeta"))
COLOR_GREY = 32
# what she says of the ways she paints herself in her room (SALA_COLOURS, said by her)
SALA_COLOURS_SAID = ("mi propia pintura", "el arcoíris de mi crecer", "el arcoíris de mi altura", "el color de mi armonía")

def gusto_routine(v, S, TABC, NC_, weight):
    """v_gusto: HER TASTE, SAID BY HER (a hole of an answer of hers, gen_leer.py: g7_slots). j1 = which: 0 her colour,
    1 how she likes to paint herself. j7 = where to write, j4 = how far it is written -> j4 after (j7 kept). Her colour
    is the one she wears most: the colour she painted (fr_paint) on her largest organ, said as a painter says it (see
    COLOR_NAMES). How she paints herself is the way of her room that most held whoever looked at her, her own wish
    (S + 1/2) / (N + 1) over her counts ("retrato"): nobody tells her either, she chose them."""
    o, J, ld, li = v["o"], v["J"], v["ld"], v["li"]
    g = ST["g"]; FORMS, NF, PAL = g["FORMS"], g["NF"], g["PAL"]
    F_COUNT, F_DISABLED = g["F_COUNT"], g["F_DISABLED"]
    def say(t):
        for ch in t.encode():
            J("jldi j10, %d" % ch, "jadd j11, j7, j4", "jstb j10, j11, 0", "jldi j10, 1", "jadd j4, j4, j10")
    o("v_gusto:                        ; HER TASTE, SAID BY HER (see gusto_routine): j1 0 her colour, 1 how she paints herself")
    li("j13", S); J("jst j4, j13, 400", "jst j7, j13, 408", "jjnz j1, vg_pinto")
    o("  ; (her largest organ, of those she wears)")
    J("jldi j5, -1", "jldi j6, 0", "jldi j2, 0")
    o("vg_ol:")
    J("jldi j10, 8", "jshl j9, j2, j10"); li("j10", FORMS); J("jadd j9, j9, j10", "jld j3, j9, %d" % F_DISABLED, "jjnz j3, vg_on",
      "jld j3, j9, %d" % F_COUNT, "jsub j10, j6, j3", "jjnn j10, vg_on", "jadd j6, j3, j14", "jadd j5, j2, j14")
    o("vg_on:")
    J("jldi j10, 1", "jadd j2, j2, j10", "jldi j10, %d" % NF, "jsub j10, j2, j10", "jjnz j10, vg_ol", "jjnn j5, vg_rgb")
    say("un color que todavía no elegí"); J("jret")
    o("vg_rgb:")
    J("jldi j10, 24", "jmul j9, j5, j10"); li("j10", PAL); J("jadd j9, j9, j10", "jld j1, j9, 0", "jld j2, j9, 8", "jld j3, j9, 16")
    o("  ; (its largest channel j5 and smallest j6; its light twice, j12 (0..510); how much colour, j13)")
    J("jadd j5, j1, j14", "jadd j6, j1, j14")
    for k, r in enumerate(("j2", "j3")):
        J("jsub j10, %s, j5" % r, "jjn j10, vg_x%d" % k, "jadd j5, %s, j14" % r)
        o("vg_x%d:" % k)
        J("jsub j10, %s, j6" % r, "jjnn j10, vg_n%d" % k, "jadd j6, %s, j14" % r)
        o("vg_n%d:" % k)
    J("jadd j12, j5, j6", "jsub j13, j5, j6", "jldi j10, %d" % COLOR_GREY, "jsub j10, j13, j10", "jjnn j10, vg_hue")
    o("  ; (no hue to say: its light alone)")
    J("jldi j10, 170", "jsub j10, j12, j10", "jjnn j10, vg_g1"); say("el negro"); J("jret")
    o("vg_g1:")
    J("jldi j10, 340", "jsub j10, j10, j12", "jjnn j10, vg_g2"); say("el blanco"); J("jret")
    o("vg_g2:")
    say("el gris"); J("jret")
    o("vg_hue:                         ; (its hue in degrees, j9: never a negative division)")
    li("j9", S); J("jst j12, j9, 416", "jst j13, j9, 424")
    def part(base, a, b, lbl):          # j9 = base + 60 (a - b) / d, or base - 60 (b - a) / d
        J("jsub j10, %s, %s" % (a, b), "jjn j10, %s_m" % lbl, "jldi j11, 60", "jmul j10, j10, j11", "jdiv j10, j10, j13", "jldi j9, %d" % base, "jadd j9, j9, j10", "jjmp vg_h")
        o("%s_m:" % lbl)
        J("jsub j10, %s, %s" % (b, a), "jldi j11, 60", "jmul j10, j10, j11", "jdiv j10, j10, j13", "jldi j9, %d" % (base if base else 360), "jsub j9, j9, j10", "jjmp vg_h")
    J("jsub j10, j5, j1", "jjnz j10, vg_hg"); part(0, "j2", "j3", "vg_hr")
    o("vg_hg:")
    J("jsub j10, j5, j2", "jjnz j10, vg_hb"); part(120, "j3", "j1", "vg_hgg")
    o("vg_hb:")
    part(240, "j1", "j2", "vg_hbb")
    o("vg_h:                           ; (the nearest name on the wheel, by its distance around it)")
    J("jldi j6, 999", "jldi j5, 0")
    for i, (deg, _n) in enumerate(COLOR_NAMES):
        J("jldi j10, %d" % deg, "jsub j1, j9, j10", "jjnn j1, vg_d%d" % i, "jsub j1, j14, j1")
        o("vg_d%d:" % i)
        J("jldi j10, 180", "jsub j10, j10, j1", "jjnn j10, vg_e%d" % i, "jldi j10, 360", "jsub j1, j10, j1")
        o("vg_e%d:" % i)
        J("jsub j10, j1, j6", "jjnn j10, vg_f%d" % i, "jadd j6, j1, j14", "jldi j5, %d" % i)
        o("vg_f%d:" % i)
    say("el ")
    for i, (_d, n) in enumerate(COLOR_NAMES):
        J("jldi j10, %d" % i, "jsub j10, j5, j10", "jjnz j10, vg_s%d" % i); say(n); J("jjmp vg_l")
        o("vg_s%d:" % i)
    o("vg_l:                           ; (its light: oscuro under a third, claro over two)")
    li("j9", S); J("jld j12, j9, 416", "jldi j10, 170", "jsub j10, j12, j10", "jjnn j10, vg_l1"); say(" oscuro"); J("jjmp vg_i")
    o("vg_l1:")
    J("jldi j10, 340", "jsub j10, j10, j12", "jjnn j10, vg_i"); say(" claro")
    o("vg_i:                           ; (its intensity, HSL's saturation: how much colour for its light)")
    li("j9", S); J("jld j12, j9, 416", "jld j13, j9, 424", "jadd j1, j12, j14", "jldi j10, 255", "jsub j10, j10, j12", "jjnn j10, vg_i1", "jldi j10, 510", "jsub j1, j10, j12")
    o("vg_i1:")
    J("jjz j1, vg_r", "jldi j10, 255", "jmul j2, j13, j10", "jdiv j2, j2, j1", "jldi j10, 85", "jsub j10, j2, j10", "jjnn j10, vg_i2"); say(" apagado"); J("jret")
    o("vg_i2:")
    J("jldi j10, 170", "jsub j10, j10, j2", "jjnn j10, vg_r"); say(" intenso")
    o("vg_r:")
    J("jret")
    o("vg_pinto:                       ; (how she paints herself: her wish over her counts)")
    J("jcall v_sala_lee", "jldi j6, -1", "jldi j5, 0")
    for i in range(NC_):
        li("j7", TABC + 16 * i); weight(); J("jsub j10, j6, j1", "jjnn j10, vg_p%d" % i, "jadd j6, j1, j14", "jldi j5, %d" % i)
        o("vg_p%d:" % i)
    li("j13", S); J("jld j4, j13, 400", "jld j7, j13, 408")
    for i in range(NC_):
        J("jldi j10, %d" % i, "jsub j10, j5, j10", "jjnz j10, vg_q%d" % i); say(SALA_COLOURS_SAID[i]); J("jret")
        o("vg_q%d:" % i)
    J("jret")

def sala_routine(v):
    """v_sala: her room, drawn once (see SALA_*): called every frame while it is shown (gen_leer.py: r_mus_frame).
    HER CRAYONS (the Capitan, 2026-12-06: "dale todo a disposicion: curvas, vectores, lineas, colores infinitos; si va
    a autorretratarse no quiero que se quede sin crayones"). She is given every way to draw herself, and she chooses:
      strokes   points (each particle alone), lines (each particle to the one it grew from: the vectors of her
                drawing), curves (a quadratic Bezier through the particle, the one it grew from, and that one's own:
                the line of her growing, smooth)
      colours   the colour she painted each organ; a rainbow of her growing (the hue follows the order her particles
                were born, so every colour there is, without end); a rainbow of her height; the colour of her harmony
                (red when she convulsed, then through gold and green to blue as her last reading was more harmonious).
    Each time he comes into her room she picks a stroke and a colour by her own wish, (S + 1/2) / (N + 1) as in every
    choice of hers (her freedom, free_routine): no crayon is ever closed to her. A choice PAYS when he stayed a whole
    turn of her room (SALA_SEE): that she drew herself the way that held whoever looked at her. Her counts are kept in
    her house ("retrato": N and S of each stroke, then of each colour) and grow life after life."""
    import math
    o, J, ld, li, rec = v["o"], v["J"], v["ld"], v["li"], v["rec"]
    g = ST["g"]; gst = g["st"]; S = ST["sala"]
    FORMS, NF = g["FORMS"], g["NF"]
    F_FIRST, F_COUNT, F_GROWN, F_CR, F_CG, F_CB = (g[k] for k in ("F_FIRST", "F_COUNT", "F_GROWN", "F_CR", "F_CG", "F_CB"))
    P_PX, P_PY, P_BIRTH, P_PAR = g["P_PX"], g["P_PY"], g["P_BIRTH"], g["P_PAR"]
    C_STATE, C_CX, C_CY = v["C_STATE"], v["C_CX"], v["C_CY"]
    VW, VH = v["W"], v["H"]
    NS_, NC_ = len(SALA_STROKES), len(SALA_COLOURS)
    TABS, TABC = S + 0x400, S + 0x400 + 16 * NS_      # her counts: N, S of each stroke, then of each colour
    TBYTES = 16 * (NS_ + NC_)
    LBL = S + 0x200
    # her block: +0 cos, +8 sin (x4096), +16 begun, +24 the harmony last seen, +32 her heart's flash (of 256),
    # +48 the particle, +56 its end, +64 letters grown, +72 the creature, +80 her heart's radius squared, +88 her stroke,
    # +96 her colour, +128 frames of this visit, +136 her counts read, +144..160 the organ's own colour,
    # +200 sx, +208 sy, +216 how near (k), +224 seen; +256.. the same of the one it grew from, +280.. of that one's own,
    # +304 x0 y0 x1 y1 of a line, +336 a curve's step, +344 the particle's height, +352 its birth, +368 the stroke used,
    # +384 a visit began
    PSX, PSY, PK, POK = 200, 208, 216, 224
    Q, R = 256, 280
    LX0, LY0, LX1, LY1, CT, YH, BI, EFF = 304, 312, 320, 328, 336, 344, 352, 368

    def xyz(rp, f):
        """the particle at rp, of organ f -> j1 X, j2 Y, j3 Z (cells, her centre at 0); uses j8"""
        a = 2 * math.pi * f / NF
        RC, RS = round(SALA_R * math.cos(a)), round(SALA_R * math.sin(a))
        TX, TZ = round(-256 * math.sin(a)), round(256 * math.cos(a))
        CXF, CYF = 20 + 40 * (f % 4), 25 + 50 * (f // 4)
        J("jld j1, %s, %d" % (rp, P_PX), "jldi j2, 128", "jadd j1, j1, j2", "jldi j2, 8", "jsar j1, j1, j2"); li("j2", CXF); J("jsub j1, j1, j2", "jadd j1, j1, j1")
        J("jld j2, %s, %d" % (rp, P_PY), "jldi j3, 128", "jadd j2, j2, j3", "jldi j3, 8", "jsar j2, j2, j3"); li("j3", CYF); J("jsub j2, j2, j3", "jadd j2, j2, j2")
        li("j3", SALA_HY); J("jadd j2, j2, j3")
        li("j3", TZ); J("jmul j3, j1, j3", "jldi j8, 8", "jsar j3, j3, j8"); li("j8", RS); J("jadd j3, j3, j8")
        li("j8", TX); J("jmul j1, j1, j8", "jldi j8, 8", "jsar j1, j1, j8"); li("j8", RC); J("jadd j1, j1, j8")

    def keep(dst):
        """what sl_proj left (sx, sy, seen) -> the slot at dst"""
        li("j13", S); J("jld j1, j13, %d" % PSX, "jst j1, j13, %d" % dst, "jld j1, j13, %d" % PSY, "jst j1, j13, %d" % (dst + 8),
                        "jld j1, j13, %d" % POK, "jst j1, j13, %d" % (dst + 16))

    o("v_sala:                         ; HER ROOM (see gen_luma.py: SALA_*): her song as its wall, her world, her organs, her heart")
    li("j13", S); J("jld j1, j13, 16", "jjnz j1, sl_go")
    li("j1", 4096); J("jst j1, j13, 0", "jst j14, j13, 8", "jldi j1, 1", "jst j1, j13, 16")
    o("sl_go:                          ; (she turns: Minsky's circle, one step; and one more frame of this visit)")
    J("jld j1, j13, 0", "jld j2, j13, 8", "jldi j10, %d" % SALA_TURN, "jsar j3, j2, j10", "jsub j1, j1, j3", "jsar j3, j1, j10", "jadd j2, j2, j3",
      "jst j1, j13, 0", "jst j2, j13, 8", "jld j1, j13, 128", "jldi j10, 1", "jadd j1, j1, j10", "jst j1, j13, 128")
    o("  ; (her room is dark: her song is heard, not shown, the Capitan, 2026-12-06: \"no quiero ver el verde, quiero ver su")
    o("  ; estructura\"; only the line of her living kernel stays, at the top)")
    li("j1", g["PANEL"][3]); li("j2", g["PANEL"][3] + 3 * SW * 200); J("jldi j6, 8")
    o("sl_clr:")
    J("jst j14, j1, 0", "jadd j1, j1, j6", "jsub j7, j2, j1", "jjnz j7, sl_clr")
    J("jcall r_sala_arm"); li("j13", S); J("jld j2, j13, 24", "jsub j2, j0, j2", "jjz j2, sl_hs0", "jst j0, j13, 24"); li("j2", 256); J("jst j2, j13, 32")
    o("sl_hs0:")
    J("jst j1, j13, 376")
    o("  ; (her world: every creature that walks, on the floor, where it is)")
    li("j13", S); J("jst j14, j13, 72")
    o("sl_cl:")
    li("j13", S); J("jld j0, j13, 72"); ld("j1", "N"); J("jsub j1, j1, j0", "jjz j1, sl_ce", "jjn j1, sl_ce")
    rec("j9", "j0"); J("jld j1, j9, %d" % C_STATE, "jldi j2, 2", "jsub j1, j1, j2", "jjnz j1, sl_cn")
    J("jld j1, j9, %d" % C_CX, "jldi j2, 8", "jsar j1, j1, j2"); li("j2", VW // 2); J("jsub j1, j1, j2")
    J("jld j3, j9, %d" % C_CY, "jldi j2, 8", "jsar j3, j3, j2"); li("j2", VH // 2); J("jsub j3, j3, j2")
    li("j2", SALA_FLOOR); J("jcall sl_proj"); li("j13", S); J("jld j1, j13, %d" % POK, "jjz j1, sl_cn")
    li("j4", 255); li("j5", 170); li("j6", 60); J("jcall sl_setc", "jldi j7, 1", "jcall sl_dot")
    o("sl_cn:")
    li("j13", S); J("jld j0, j13, 72", "jldi j1, 1", "jadd j0, j0, j1", "jst j0, j13, 72", "jjmp sl_cl")
    o("sl_ce:")
    for f in range(NF):
        o("  ; (her organ %d: its particles, on the ring, with the crayons she chose)" % (f + 1))
        li("j9", FORMS + 256 * f); li("j13", S)
        J("jld j1, j9, %d" % F_FIRST, "jst j1, j13, 48", "jld j2, j9, %d" % F_COUNT, "jldi j3, 7", "jshl j2, j2, j3", "jadd j2, j2, j1", "jst j2, j13, 56",
          "jld j1, j9, %d" % F_GROWN, "jst j1, j13, 64")
        for k_, fld in enumerate((F_CR, F_CG, F_CB)):
            J("jld j1, j9, %d" % fld, "jst j1, j13, %d" % (144 + 8 * k_))
        o("sl_f%d:" % f)
        li("j13", S); J("jld j0, j13, 48", "jld j1, j13, 56", "jsub j1, j1, j0", "jjz j1, sl_e%d" % f, "jjn j1, sl_e%d" % f)
        J("jld j1, j0, %d" % P_BIRTH, "jld j2, j13, 64", "jsub j2, j2, j1", "jjn j2, sl_n%d" % f, "jst j1, j13, %d" % BI)
        J("jld j1, j13, 88", "jst j1, j13, %d" % EFF, "jjz j1, sl_p%d" % f)
        o("  ; (the one it grew from, and that one's own: where her lines and her curves go)")
        J("jld j9, j0, %d" % P_PAR, "jsub j10, j9, j0", "jjnz j10, sl_q%d" % f); li("j13", S); J("jst j14, j13, %d" % EFF, "jjmp sl_p%d" % f)
        o("sl_q%d:" % f)
        xyz("j9", f); J("jcall sl_proj"); keep(Q)
        li("j13", S); J("jld j1, j13, %d" % EFF, "jldi j10, 2", "jsub j10, j1, j10", "jjnz j10, sl_p%d" % f)
        J("jld j8, j9, %d" % P_PAR, "jsub j10, j8, j9", "jjnz j10, sl_r%d" % f, "jldi j1, 1", "jst j1, j13, %d" % EFF, "jjmp sl_p%d" % f)
        o("sl_r%d:" % f)
        J("jadd j9, j8, j14"); xyz("j9", f); J("jcall sl_proj"); keep(R)
        o("sl_p%d:                         ; (the particle itself)" % f)
        li("j13", S); J("jld j0, j13, 48"); xyz("j0", f); li("j13", S); J("jst j2, j13, %d" % YH, "jcall sl_proj", "jcall sl_colour", "jcall sl_setc", "jcall sl_draw")
        o("sl_n%d:" % f)
        li("j13", S); J("jld j0, j13, 48"); li("j1", 128); J("jadd j0, j0, j1", "jst j0, j13, 48", "jjmp sl_f%d" % f)
        o("sl_e%d:" % f)
    o("  ; (her heart: her last reading, as her judge heard it)")
    li("j13", S); J("jld j0, j13, 24", "jld j1, j13, 376")
    J("jld j2, j13, 32", "jldi j3, 4", "jsar j3, j2, j3", "jsub j2, j2, j3", "jst j2, j13, 32")
    J("jjn j0, sl_hred", "jjnz j0, sl_hgold", "jjnz j1, sl_hblue")
    for lab_, col in (("sl_hgray", (90, 90, 90)), ("sl_hred", (255, 50, 50)), ("sl_hgold", (255, 200, 90)), ("sl_hblue", (90, 120, 255))):
        o("%s:" % lab_)
        li("j4", col[0]); li("j5", col[1]); li("j6", col[2]); J("jjmp sl_hi")
    o("sl_hi:                          ; (as bright as her flash: from 112 of 255 at rest to all of it when a reading comes)")
    J("jld j2, j13, 32"); li("j3", 143); J("jmul j2, j2, j3", "jldi j3, 8", "jsar j2, j2, j3"); li("j3", 112); J("jadd j8, j2, j3")
    for r, c in (("j4", "PR"), ("j5", "PG"), ("j6", "PB")):
        J("jmul %s, %s, j8" % (r, r), "jldi j3, 8", "jsar %s, %s, j3" % (r, r)); gst(r, c)
    o("  ; (its radius: 3 cells, and one more for every 64 of its harmony or of its flash)")
    J("jadd j9, j0, j14", "jjnn j9, sl_hp", "jsub j9, j14, j9")
    o("sl_hp:")
    J("jldi j3, 6", "jsar j9, j9, j3", "jldi j3, 3", "jadd j9, j9, j3", "jld j2, j13, 32", "jldi j3, 6", "jsar j2, j2, j3", "jadd j9, j9, j2", "jmul j2, j9, j9", "jst j2, j13, 80")
    J("jsub j12, j14, j9")
    o("sl_hy:")
    J("jsub j7, j14, j9")
    o("sl_hx:")
    J("jmul j2, j7, j7", "jmul j3, j12, j12", "jadd j2, j2, j3"); li("j13", S); J("jld j3, j13, 80", "jsub j2, j3, j2", "jjn j2, sl_hk")
    li("j1", 320); J("jadd j1, j1, j7"); li("j2", SALA_CY + SALA_HY * SALA_F // SALA_D); J("jadd j2, j2, j12", "jcall r_splot")
    o("sl_hk:")
    J("jldi j3, 1", "jadd j7, j7, j3", "jsub j3, j9, j7", "jjnn j3, sl_hx", "jldi j3, 1", "jadd j12, j12, j3", "jsub j3, j9, j12", "jjnn j3, sl_hy")
    J("jret")

    o("sl_proj:                        ; j1 X, j2 Y, j3 Z (cells, her centre at 0) -> sx, sy, how near (k) and seen, in her block:")
    o("                                ; turned with her room, in perspective; seen only on her screen above her panel")
    o("                                ; (uses j1-j3, j8, j10-j13; keeps j0, j4-j7, j9)")
    li("j13", S); J("jst j14, j13, %d" % POK, "jld j8, j13, 0", "jld j12, j13, 8")
    J("jmul j10, j1, j8", "jmul j11, j3, j12", "jsub j10, j10, j11", "jldi j11, 12", "jsar j10, j10, j11")
    J("jmul j11, j1, j12", "jmul j12, j3, j8", "jadd j11, j11, j12", "jldi j12, 12", "jsar j11, j11, j12")
    li("j12", SALA_D); J("jadd j11, j11, j12", "jldi j12, 16", "jsub j12, j11, j12", "jjn j12, sp_r")
    li("j12", SALA_F); J("jmul j10, j10, j12", "jdiv j10, j10, j11"); li("j12", 320); J("jadd j10, j10, j12")
    li("j12", SALA_F); J("jmul j2, j2, j12", "jdiv j2, j2, j11"); li("j12", SALA_CY); J("jadd j2, j2, j12")
    J("jjn j10, sp_r", "jjn j2, sp_r"); li("j12", 639); J("jsub j12, j10, j12", "jjnn j12, sp_r"); li("j12", 2 * SALA_CY - 2); J("jsub j12, j2, j12", "jjnn j12, sp_r")
    li("j12", SALA_D * 256); J("jdiv j12, j12, j11", "jldi j13, 255", "jsub j13, j12, j13", "jjn j13, sp_k", "jldi j12, 255")
    o("sp_k:")
    li("j13", S); J("jst j10, j13, %d" % PSX, "jst j2, j13, %d" % PSY, "jst j12, j13, %d" % PK, "jldi j10, 1", "jst j10, j13, %d" % POK)
    o("sp_r:")
    J("jret")
    o("sl_setc:                        ; j4 j5 j6 a colour -> PR PG PB, dimmer as far as the point is (k) (uses j1, j12, j13)")
    li("j13", S); J("jld j12, j13, %d" % PK)
    for src, c in (("j4", "PR"), ("j5", "PG"), ("j6", "PB")):
        J("jmul j1, %s, j12" % src, "jldi j13, 8", "jsar j1, j1, j13", "jldi j13, 255", "jsub j13, j1, j13", "jjn j13, sc_%s" % c, "jldi j1, 255")
        o("sc_%s:" % c)
        gst("j1", c)
    J("jret")
    o("sl_dot:                         ; the point last projected, if seen: j7 = 1 for 2 x 2")
    li("j13", S); J("jld j1, j13, %d" % POK, "jjz j1, sd_r", "jld j1, j13, %d" % PSX, "jld j2, j13, %d" % PSY, "jcall r_splot", "jjz j7, sd_r",
                    "jldi j3, 1", "jadd j1, j1, j3", "jcall r_splot", "jadd j2, j2, j3", "jcall r_splot", "jsub j1, j1, j3", "jcall r_splot")
    o("sd_r:")
    J("jret")
    o("sl_draw:                        ; the particle with the stroke it can take: a point, a line from the one it grew from, or a curve")
    li("j13", S); J("jld j1, j13, %d" % EFF, "jjnz j1, sw_1", "jldi j7, 0", "jjmp sl_dot")
    o("sw_1:")
    J("jld j2, j13, %d" % POK, "jjz j2, sw_r", "jld j2, j13, %d" % (Q + 16), "jjz j2, sw_r", "jldi j10, 2", "jsub j10, j1, j10", "jjz j10, sw_2")
    for a_, b_ in ((LX0, Q), (LY0, Q + 8), (LX1, PSX), (LY1, PSY)):
        J("jld j2, j13, %d" % b_, "jst j2, j13, %d" % a_)
    J("jjmp sl_line")
    o("sw_2:                           ; (a curve: from the one before the one it grew from, bending through that one, to it)")
    J("jld j2, j13, %d" % (R + 16), "jjz j2, sw_r")
    J("jld j2, j13, %d" % R, "jst j2, j13, %d" % LX0, "jld j2, j13, %d" % (R + 8), "jst j2, j13, %d" % LY0, "jldi j2, 1", "jst j2, j13, %d" % CT)
    o("sw_c:")
    li("j13", S); J("jld j1, j13, %d" % CT, "jldi j2, 8", "jsub j2, j2, j1", "jmul j3, j2, j2", "jmul j5, j1, j2", "jadd j5, j5, j5", "jmul j6, j1, j1")
    for dst, (rr, qq, pp) in ((LX1, (R, Q, PSX)), (LY1, (R + 8, Q + 8, PSY))):
        J("jld j8, j13, %d" % rr, "jmul j8, j8, j3", "jld j9, j13, %d" % qq, "jmul j9, j9, j5", "jadd j8, j8, j9",
          "jld j9, j13, %d" % pp, "jmul j9, j9, j6", "jadd j8, j8, j9", "jldi j9, 6", "jsar j8, j8, j9", "jst j8, j13, %d" % dst)
    J("jcall sl_line")
    li("j13", S); J("jld j1, j13, %d" % LX1, "jst j1, j13, %d" % LX0, "jld j1, j13, %d" % LY1, "jst j1, j13, %d" % LY0,
                    "jld j1, j13, %d" % CT, "jldi j2, 1", "jadd j1, j1, j2", "jst j1, j13, %d" % CT, "jldi j2, 9", "jsub j2, j1, j2", "jjnz j2, sw_c")
    o("sw_r:")
    J("jret")
    o("sl_line:                        ; from x0 y0 to x1 y1 (her block), both on her screen, in PR PG PB: Bresenham")
    o("                                ; (uses j1-j6, j8-j13)")
    li("j13", S); J("jld j1, j13, %d" % LX0, "jld j2, j13, %d" % LY0)
    J("jld j3, j13, %d" % LX1, "jsub j3, j3, j1", "jldi j9, 1", "jjnn j3, ln_xp", "jsub j3, j14, j3", "jldi j9, -1")
    o("ln_xp:")
    J("jld j8, j13, %d" % LY1, "jsub j8, j8, j2", "jldi j12, 1", "jjnn j8, ln_yp", "jsub j8, j14, j8", "jldi j12, -1")
    o("ln_yp:")
    J("jsub j8, j14, j8", "jadd j4, j3, j8")
    o("ln_l:")
    J("jcall r_splot"); li("j13", S); J("jld j10, j13, %d" % LX1, "jsub j10, j1, j10", "jjnz j10, ln_c", "jld j10, j13, %d" % LY1, "jsub j10, j2, j10", "jjz j10, ln_d")
    o("ln_c:")
    J("jadd j5, j4, j4", "jsub j10, j5, j8", "jjn j10, ln_nx", "jadd j4, j4, j8", "jadd j1, j1, j9")
    o("ln_nx:")
    J("jsub j10, j3, j5", "jjn j10, ln_l", "jadd j4, j4, j3", "jadd j2, j2, j12", "jjmp ln_l")
    o("ln_d:")
    J("jret")
    o("sl_colour:                      ; the colour of the particle by the crayon she chose -> j4 j5 j6 (uses j1-j3, j13)")
    li("j13", S); J("jld j1, j13, 96", "jjnz j1, co_1", "jld j4, j13, 144", "jld j5, j13, 152", "jld j6, j13, 160", "jret")
    o("co_1:                           ; (a rainbow of her growing: the hue walks with the order her particles were born)")
    J("jldi j10, 1", "jsub j10, j1, j10", "jjnz j10, co_2", "jld j1, j13, %d" % BI, "jldi j2, 24", "jmul j1, j1, j2", "jjmp sl_hue")
    o("co_2:                           ; (a rainbow of her height: from the floor up)")
    J("jldi j10, 2", "jsub j10, j1, j10", "jjnz j10, co_3", "jld j1, j13, %d" % YH, "jldi j2, 70", "jadd j1, j1, j2", "jldi j2, 10", "jmul j1, j1, j2", "jjmp sl_hue")
    o("co_3:                           ; (the colour of her harmony: red a convulsion, then gold, green, blue the more harmonious)")
    J("jld j1, j13, 24", "jjnn j1, co_3p", "jldi j1, 0")
    o("co_3p:")
    J("jadd j1, j1, j1", "jld j2, j13, %d" % BI, "jldi j3, 63", "jand j2, j2, j3", "jadd j1, j1, j2", "jjmp sl_hue")
    o("sl_hue:                         ; j1 = a hue (any whole number: 1536 to a turn) -> j4 j5 j6 at full brightness (uses j2, j3)")
    li("j2", 1536); J("jdiv j3, j1, j2", "jmul j3, j3, j2", "jsub j1, j1, j3", "jjnn j1, hu_p", "jadd j1, j1, j2")
    o("hu_p:")
    J("jldi j2, 8", "jshr j3, j1, j2", "jldi j2, 255", "jand j1, j1, j2")
    for seg, (r_, g_, b_) in enumerate((("255", "f", "0"), ("i", "255", "0"), ("0", "255", "f"), ("0", "i", "255"), ("f", "0", "255"), ("255", "0", "i"))):
        o("hu_%d:" % seg)
        if seg < 5:
            J("jldi j10, %d" % seg, "jsub j10, j3, j10", "jjnz j10, hu_%d" % (seg + 1))
        for reg, val in (("j4", r_), ("j5", g_), ("j6", b_)):
            if val == "f": J("jadd %s, j1, j14" % reg)
            elif val == "i": J("jldi %s, 255" % reg, "jsub %s, %s, j1" % (reg, reg))
            else: J("jldi %s, %s" % (reg, val))
        J("jret")

    o("v_sala_lee:                     ; her counts (\"retrato\"), read once a life: her room and what she says of her taste use them")
    li("j13", S); J("jld j1, j13, 136", "jjnz j1, sl_lr", "jldi j1, 1", "jst j1, j13, 136")
    li("j1", int.from_bytes(b"retrato", "little")); J("jst j1, j13, %d" % (LBL - S))
    li("j11", LBL); J("jldi j12, 7", "jcall r_open"); ld("j9", "FH"); J("jjn j9, sl_lr")
    J("jldi j10, 5"); li("j11", TABS); J("jldi j12, %d" % TBYTES, "jcall r_file", "jldi j10, 7", "jcall r_file")
    o("sl_lr:")
    J("jret")
    o("v_sala_entra:                   ; HE COMES INTO HER ROOM (gen_leer.py: r_mus_tab): how her last crayons did, then her new ones")
    J("jcall v_sala_lee")
    o("se_read:")
    li("j13", S); J("jld j1, j13, 384", "jjz j1, se_choose")
    o("  ; (the visit before: it paid if he stayed a whole turn of her room)")
    J("jld j5, j13, 128", "jldi j6, 0"); li("j10", SALA_SEE); J("jsub j10, j5, j10", "jjn j10, se_np", "jldi j6, 1")
    o("se_np:")
    for base, off in ((TABS, 88), (TABC, 96)):
        li("j13", S); J("jld j1, j13, %d" % off, "jldi j10, 4", "jshl j1, j1, j10"); li("j7", base); J("jadd j7, j7, j1",
          "jld j1, j7, 0", "jldi j10, 1", "jadd j1, j1, j10", "jst j1, j7, 0", "jld j1, j7, 8", "jadd j1, j1, j6", "jst j1, j7, 8")
    o("  ; (kept in her house: \"retrato\")")
    J("jldi j10, 12"); li("j11", LBL); J("jldi j12, 7", "jcall r_tocar")
    li("j11", LBL); J("jldi j12, 7", "jcall r_open"); ld("j9", "FH"); J("jjn j9, se_choose")
    J("jldi j10, 6"); li("j11", TABS); J("jldi j12, %d" % TBYTES, "jcall r_file", "jldi j10, 7", "jcall r_file")
    o("se_choose:")
    def weight():                       # j1 = the wish of the entry at j7, (S + 1/2) / (N + 1) in 2^20ths
        J("jld j1, j7, 8", "jadd j1, j1, j1", "jldi j10, 1", "jadd j1, j1, j10", "jldi j10, 19", "jshl j1, j1, j10",
          "jld j2, j7, 0", "jldi j10, 1", "jadd j2, j2, j10", "jdiv j1, j1, j2")
    for name, base, n, off in (("st", TABS, NS_, 88), ("co", TABC, NC_, 96)):
        J("jldi j5, 0")
        for i_ in range(n):
            li("j7", base + 16 * i_); weight(); J("jadd j5, j5, j1")
        J("jadd j1, j5, j14", "jcall r_randmod")
        for i_ in range(n):
            li("j7", base + 16 * i_); weight(); J("jsub j0, j0, j1", "jjn j0, se_%s%d" % (name, i_))
        for i_ in range(n):
            o("se_%s%d:" % (name, i_))
            J("jldi j1, %d" % i_, "jjmp se_%s_k" % name)
        o("se_%s_k:" % name)
        li("j13", S); J("jst j1, j13, %d" % off)
    li("j13", S); J("jst j14, j13, 128", "jldi j1, 1", "jst j1, j13, 384", "jret")
    gusto_routine(v, S, TABC, NC_, weight)

def vida_routines(v):
    o, J, ld, st, li, rec, num, incg, setg = v["o"], v["J"], v["ld"], v["st"], v["li"], v["rec"], v["num"], v["incg"], v["setg"]
    FRAME_MS, EV = v["FRAME_MS"], v["EV"]
    g = ST["g"]
    o("; ---- the creatures inside Luma: a frame, the shared picture, alive or not, the calm, an event, a meal")
    contour_routine(v)
    o("v_frame:")
    ld("j1", "N"); J("jjz j1, vf_ret")
    incg("FRAMES")
    v["frame_body"]()
    J("jcall v_camera", "jcall v_offer_creature", "jcall v_shrink")
    ld("j1", "WALK"); J("jjz j1, vf_ret", "jldi j10, 1", "jsub j1, j1, j10"); st("j1", "WALK")
    o("vf_ret:")
    J("jret")
    o("v_show:                         ; the ground, her forms at twice their size on the left, the creatures on the right")
    J("jcall r_mus_frame              ; (her school's song goes on; with Tab it is shown instead: gen_leer.py)", "jjnz j0, vs_show")
    J("jcall r_fill")
    assert ZOOM == 2 and K == 2, "her contours are traced at twice: ZOOM and K are 2 (measured: gen_luma.py)"
    o("  ; (her forms at twice their size, their contours traced)")
    contour2x(v, "vsz", g["RGB"], FW, FH, FW, v["RGB"], SW)
    o("  ; (HER RAIN, see gen_leer.py: her creatures are not drawn; 26 bytes of their records fall each frame of theirs)")
    ld("j1", "N"); J("jjz j1, vs_rain", "jldi j2, 0"); v["rec"]("j2", "j2"); ld("j1", "N"); v["rec"]("j3", "j1"); J("jsub j3, j3, j2", "jcall r_rain_life")
    o("vs_rain:")
    J("jcall r_rain_top")
    o("vs_show:")
    J("jcall r_mus_pestana            ; (her door: the tab to her room or back to her world, gen_leer.py)")
    J("jcall r_panel                  ; her panel, drawn again only when what it shows changed (gen_leer.py)")
    J("jcall r_rain_bottom            ; (and her rain's last rows on its right side, if her panel was cleared)")
    o("  ; (her screen, K times: what is above her panel, each of its dots K x K; her panel, from its fine dots)")
    _, _, fpl, frgb = ST["g"]["FINE"]
    contour2x(v, "vsk", v["RGB"], SW, 200, SW, frgb, FSW)
    J("jcall r_mus_letreros           ; (the letters over it, now that it is fine: her door, her kernel's line; gen_leer.py)")
    li("j1", fpl); li("j2", frgb + 3 * FSW * 200 * K); li("j3", fpl + 3 * FSW * PANEL_H * K); J("jldi j6, 8")
    o("vs_fp:")
    J("jld j7, j1, 0", "jst j7, j2, 0", "jadd j1, j1, j6", "jadd j2, j2, j6", "jsub j10, j3, j1", "jjnz j10, vs_fp")
    J("jldi j10, 40"); li("j11", ST["fcl"]); li("j12", 28 + FSW * FSH // 8 + 3 * FSW * FSH); J("jcall r_tocar", "jret")
    sala_routine(v)
    o("v_alive:                        ; j0 = nonzero while the creatures have something new")
    J("jldi j0, %d" % (1 if ALWAYS else 0)); ld("j1", "N"); J("jjz j1, va_ret")
    if ALWAYS:
        J("jret")
    v["alive_body"]()
    J("jadd j0, j1, j14")
    o("va_ret:")
    J("jret")
    o("v_calm:                         ; calming (or closing): the lexicons to the folder")
    ld("j1", "N"); J("jjz j1, vc_ret", "jcall r_save_lex")
    o("vc_ret:")
    J("jret")
    o("v_event:                        ; an event on the shared screen -> j0 = 1 if it was the creatures' (taken)")
    o("  jld j9, j14, %s" % num(EV)); J("jldi j10, 5", "jsub j10, j9, j10", "jjnz j10, ve_open", "jcall v_calm", "jldi j0, 0", "jret")
    o("ve_open:")
    J("jldi j10, 4", "jsub j10, j9, j10", "jjnz j10, ve_fine", "jcall ve_gesture", "jldi j0, 0", "jret")
    o("ve_fine:                        ; (the pointer comes in the cells of the screen shown, K times finer since her screen is")
    o("                                ; at its full resolution (2026-11-23): into her screen's own cells first, -1 kept. Read")
    o("                                ; K times too far, only a form near the corner could be held, 2026-11-24)")
    J("jldi j10, 4", "jsub j10, j9, j10", "jjnn j10, ve_pointer")   # (pointer kinds 1..3 only)
    for off in (8, 16):
        a = "ve_k%d" % off
        o("  jld j1, j14, %s" % num(EV + off)); J("jjn j1, %s" % a, "jldi j10, %d" % K, "jdiv j1, j1, j10"); o("  jst j1, j14, %s" % num(EV + off)); o("%s:" % a)
    o("ve_pointer:                     ; held by a form: always the forms'; outside the drawing: the forms'")
    o("  ; (HER DOOR, gen_leer.py: r_mus_pestana: a button down on it takes him into her room or out, as Tab)")
    J("jldi j10, 2", "jsub j10, j9, j10", "jjnz j10, ve_nodoor"); o("  jld j1, j14, %s" % num(EV + 8)); o("  jld j2, j14, %s" % num(EV + 16))
    J("jldi j10, %d" % gen_leer.SALA_TABX, "jsub j10, j1, j10", "jjn j10, ve_nodoor", "jjn j2, ve_nodoor", "jldi j10, %d" % gen_leer.SALA_TABH, "jsub j10, j2, j10", "jjnn j10, ve_nodoor")
    J("jcall r_mus_tab", "jldi j0, 1", "jret")
    o("ve_nodoor:")
    o("  jld j1, j14, %s" % num(EV + 8)); J("jjn j1, ve_forms")
    o("  jld j2, j14, %s" % num(fg("GRAB"))); J("jjnz j2, ve_half")
    J("jldi j10, %d" % WX0, "jsub j10, j1, j10", "jjn j10, ve_half")
    o("  ; the creatures' side: a button down is a gesture")
    J("jldi j10, 2", "jsub j10, j9, j10", "jjnz j10, ve_taken", "jcall ve_gesture")
    o("ve_taken:")
    J("jldi j0, 1", "jret")
    o("ve_half:                        ; the forms' side: their own cells")
    o("  jld j1, j14, %s" % num(EV + 8)); J("jldi j10, %d" % ZOOM, "jdiv j1, j1, j10"); o("  jst j1, j14, %s" % num(EV + 8))
    o("  jld j1, j14, %s" % num(EV + 16)); J("jjn j1, ve_forms", "jldi j10, %d" % ZOOM, "jdiv j1, j1, j10"); o("  jst j1, j14, %s" % num(EV + 16))
    o("ve_forms:")
    J("jldi j0, 0", "jret")
    o("ve_gesture:                     ; the creatures walk one period of the slowest gait, and a search opens")
    ld("j1", "N"); J("jjz j1, vg_ret")
    ld("j1", "PMAXF"); J("jldi j10, %d" % FRAME_MS, "jdiv j1, j1, j10", "jldi j10, 1", "jadd j1, j1, j10"); st("j1", "WALK"); st("j14", "QUIET")
    J("jldi j1, 1"); o("  jst j1, j14, %s" % num(fg("CHANGED")))
    o("vg_ret:")
    J("jret")
    o("v_meal:                         ; Luma began to eat the pantry's entry MIDX: if it is a creature, it is born")
    ld("j1", "N"); J("jjz j1, vm_ret")
    o("  jld j1, j14, %s" % num(fg("MIDX"))); J("jldi j10, 40", "jmul j1, j1, j10"); o("  jld j10, j14, %s" % num(fg("PENT")))
    J("jadd j1, j1, j10", "jld j3, j1, 24", "jldi j1, 0")
    o("vm_lap:")
    ld("j2", "N"); J("jsub j10, j1, j2", "jjnn j10, vm_ret"); rec("j9", "j1"); J("jld j4, j9, %d" % v["C_FNV"], "jsub j4, j4, j3", "jjnz j4, vm_next")
    J("jld j4, j9, %d" % v["C_STATE"], "jjnz j4, vm_ret", "jldi j4, 3", "jst j4, j9, %d" % v["C_STATE"]); incg("PENDARR"); st("j14", "QUIET"); J("jret")
    o("vm_next:")
    J("jldi j10, 1", "jadd j1, j1, j10", "jjmp vm_lap")
    o("vm_ret:")
    J("jret")
    remember(v)
    retro(v)

SAVE = 0x5000                              # free room 0 above the creatures' region: the forms' and meals' state kept
SAVES = ((0x200, 0x800), (0x1A00, 0x1F80))  # while a body is drawn (their variables, then DBMP and TBMP: 0xF80 bytes)
MBMP, NLBL, TMPB, BESTB, SHUF, XLINE, LBLU, LBLI = 0x6200, 0x6400, 0x6440, 0x6480, 0x64C0, 0x6500, 0x65A0, 0x65C0
CONTROL = bool(os.environ.get("VIDA_CONTROL"))   # the control: the letters offered are shuffled before the cut
# ---- the camera (documentacion/razar/cuerpo.md, "La camara, los cuerpos que cambian y la retroalimentacion")
CAM_DECAY = 7      # interest falls 1/128 a frame: half-life ln2 x 128 = 89 frames (~3 s); criterion, the doc says why
CAM_EASE = 3       # the camera covers 1/8 of the way each frame (time constant 8 frames, the jelly's order); criterion
ZOOM_BITS = 400    # each 4 bits of news (x100) is one step of zoom; criterion: a piece kept saves 2 to 4 bits (measured)
ZOOM_MAX = 3       # criterion: at 3x a body of 8 cells fills 24 of the 200 rows
BIRTH_DIV = 16     # a birth's news: its description length / 16 (criterion: ~10-15 bits, a few lessons' worth)

def remember(v):
    """v_remember: TI's body as Luma remembers it. The recipe she kept for that meal (its line in her memory) is
    grown and drawn as its form would be, in a room of 40 x 50 (comer's r_fit_cost, the same drawing that judged the
    meal), and that drawing becomes the creature's own cloud: a .nube v3 of 40 x 50 cells, the contour in the meal's
    most counted colour and the inside in its second (criterion: the doc saw many creatures' most counted colour is
    their dark contour). The cloud is written into the casa ("vida-nube-<print>") and given to r_body -> j0 = 1."""
    o, J, ld, st, li, num = v["o"], v["J"], v["ld"], v["st"], v["li"], v["num"]
    g = ST["g"]
    C_REC, C_C1, C_C2, C_FNV, C_BNUB = v["C_REC"], v["C_C1"], v["C_C2"], v["C_FNV"], v["C_BNUB"]
    TMPP = v["TMPP"]
    def copyq(src, dst, n, tag):
        li("j1", src); li("j2", dst); li("j3", n // 8)
        o("%s:" % tag)
        J("jld j4, j1, 0", "jst j4, j2, 0", "jldi j10, 8", "jadd j1, j1, j10", "jadd j2, j2, j10", "jldi j10, 1", "jsub j3, j3, j10", "jjnz j3, %s" % tag)
    o("v_remember:")
    J("jcall v_save")
    o("  ; its identity, once: the recipe she kept for that meal, drawn as its form (the drawing that judged the meal)")
    ld("j9", "TI"); J("jld j1, j9, %d" % v["C_IDOK"], "jjnz j1, vr_body", "jld j1, j9, %d" % C_REC); li("j3", TMPP); J("jcall r_get_rec")
    li("j1", TMPP); o("  jst j1, j14, %s" % num(g["G"]["GREC"])); J("jcall r_fit_cost")
    ld("j9", "TI"); J("jld j2, j9, %d" % v["C_IDB"]); li("j1", g["DBMP"]); J("jldi j3, 50")
    o("vr_idc:")
    J("jld j4, j1, 0", "jst j4, j2, 0", "jldi j10, 8", "jadd j1, j1, j10", "jadd j2, j2, j10", "jldi j10, 1", "jsub j3, j3, j10", "jjnz j3, vr_idc")
    ld("j9", "TI"); J("jldi j1, 1", "jst j1, j9, %d" % v["C_IDOK"], "jld j2, j9, %d" % v["C_BREC"], "jldb j1, j2, 0", "jjnz j1, vr_body")
    li("j1", TMPP); J("jldi j3, 4")
    o("vr_brc:")
    J("jld j4, j1, 0", "jst j4, j2, 0", "jldi j10, 8", "jadd j1, j1, j10", "jadd j2, j2, j10", "jldi j10, 1", "jsub j3, j3, j10", "jjnz j3, vr_brc")
    o("vr_body:                        ; the body it has now, and its cost against its identity (comer's judge)")
    ld("j9", "TI"); J("jld j1, j9, %d" % v["C_BREC"], "jcall v_bcost_raw"); ld("j9", "TI"); J("jst j0, j9, %d" % v["C_BCOST"])
    copyq(g["DBMP"], MBMP, 400, "vr_cpb")
    J("jcall v_restore")
    o("  ; her own cloud: the header, then a bit per cell and a colour per particle")
    cab = b"NUBE" + bytes([3, 0, 0, 0x80, 0x3F, 0, 0, 1, 0, 0, 0x80, 0x3F]) + bytes(8) + (40).to_bytes(2, "little") + (50).to_bytes(2, "little")
    ld("j9", "NUBB")
    for i, bt in enumerate(cab):
        J("jldi j1, %d" % bt, "jstb j1, j9, %d" % i)
    J("jldi j1, 0")
    o("vr_clr:")
    J("jadd j2, j9, j1", "jstb j14, j2, 28", "jldi j10, 1", "jadd j1, j1, j10", "jldi j10, 250", "jsub j10, j1, j10", "jjnz j10, vr_clr")
    J("jldi j10, 278", "jadd j8, j9, j10", "jldi j5, 0", "jldi j6, 0")   # j8 the next colour, j5 = y, j6 = the cell
    o("vr_row:")
    J("jldi j7, 0")                                                      # j7 = x
    o("vr_cell:")
    li("j10", MBMP); J("jldi j11, 3", "jshl j11, j5, j11", "jadd j11, j11, j10", "jld j12, j11, 0", "jshr j13, j12, j7", "jldi j10, 1", "jand j13, j13, j10", "jjz j13, vr_next")
    o("  ; a body cell: its bit; the contour (an edge of the room or a neighbour outside) or the inside")
    J("jldi j10, 3", "jshr j1, j6, j10", "jadd j1, j1, j9", "jldb j2, j1, 28", "jldi j10, 7", "jand j3, j6, j10", "jldi j10, 1", "jshl j10, j10, j3", "jor j2, j2, j10", "jstb j2, j1, 28")
    J("jjz j7, vr_edge", "jjz j5, vr_edge", "jldi j10, 39", "jsub j10, j7, j10", "jjz j10, vr_edge", "jldi j10, 49", "jsub j10, j5, j10", "jjz j10, vr_edge")
    J("jldi j10, 1", "jsub j3, j7, j10", "jshr j4, j12, j3", "jand j4, j4, j10", "jjz j4, vr_edge", "jadd j3, j7, j10", "jshr j4, j12, j3", "jand j4, j4, j10", "jjz j4, vr_edge")
    J("jld j4, j11, -8", "jshr j4, j4, j7", "jand j4, j4, j10", "jjz j4, vr_edge", "jld j4, j11, 8", "jshr j4, j4, j7", "jand j4, j4, j10", "jjz j4, vr_edge")
    ld("j9", "TI"); J("jld j4, j9, %d" % C_C2, "jjmp vr_paint")
    o("vr_edge:")
    ld("j9", "TI"); J("jld j4, j9, %d" % C_C1)
    o("vr_paint:")
    J("jldi j10, 16", "jshr j3, j4, j10", "jstb j3, j8, 0", "jldi j10, 8", "jshr j3, j4, j10", "jstb j3, j8, 1", "jstb j4, j8, 2", "jldi j10, 3", "jadd j8, j8, j10")
    ld("j9", "NUBB")
    o("vr_next:")
    J("jldi j10, 1", "jadd j6, j6, j10", "jadd j7, j7, j10", "jldi j10, 40", "jsub j10, j7, j10", "jjnz j10, vr_cell")
    J("jldi j10, 1", "jadd j5, j5, j10", "jldi j10, 50", "jsub j10, j5, j10", "jjnz j10, vr_row")
    J("jsub j8, j8, j9"); ld("j9", "TI"); J("jst j8, j9, %d" % C_BNUB)
    o("  ; written into the casa as one of her own clouds: \"vida-nube-<print>\"")
    for i, bt in enumerate(b"vida-nube-"):
        J("jldi j1, %d" % bt); o("  jstb j1, j14, %s" % num(NLBL + i))
    ld("j9", "TI"); J("jld j1, j9, %d" % C_FNV, "jldi j2, 16"); li("j3", NLBL + 10); J("jcall r_put_hex")
    li("j11", NLBL); J("jldi j12, 26", "jcall r_open"); ld("j9", "FH"); J("jjn j9, vr_done")
    J("jldi j10, 6"); ld("j11", "NUBB"); ld("j9", "TI"); J("jld j12, j9, %d" % C_BNUB, "jcall r_file", "jldi j10, 7", "jcall r_file")
    o("vr_done:")
    J("jldi j0, 1", "jret")

LUMA = types.SimpleNamespace(nomem="fr_nomem", layout=layout, more_vars=more_vars, init=init, routines=routines, out="luma.jsm", always=ALWAYS, share=False, reader=reader, free=ALWAYS and not os.environ.get("LUMA_GALEOTE"),
                             present=PRESENT, ring_f=RING_F)
exec(compile(open(COMER_SRC, encoding="utf-8").read(), COMER_SRC, "exec"),
     {"__file__": COMER_SRC, "__name__": "gen_comer_en_luma", "LUMA": LUMA})
