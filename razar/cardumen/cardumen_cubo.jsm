; Razar's school of any size, as a cabin that sings words (Capitan, 2026-11-06: "if 7^3 is not enough, let it model
; its own size"). The school of cardumen_canto.jsm (harmony, the top face answering, waves that cross) with a side n the
; will chooses: n * n * n pieces, its tables in a room to that measure, nothing fixed to 64 pieces. It is the child of
; the will (voluntad_acertijos.jsm); the two talk in words (requests 30 say, 31 read):
;   5 born: quiet (it never learns) if bit 8, keeping each piece's total if bit 9 (conserve_piece in modelo.pl), the
;     side n in bits 16..23, the seed in bits 24... It answers how many
;     bytes its tables need, or 0 if the room it has is enough: a child's request for memory would wait for its
;     mother's signature, so she builds the room and moves it here (request 23), says so, and it takes it (25).
;   6 a song with the exact pieces of each greeting: how many in bits 8..15 (at most 255), bit 16 if it is only heard
;     (it does not learn from it), then one word per greeting,
;     its 3 pieces in bits 0..15, 16..31, 32..47. Each pulse a wave of its own, their pushes adding up. It answers how
;     many steps the song lasted, then the top face of every step as a stream of bits (step t, top piece j at bit
;     t * n^2 + j, 64 per word); and the shape learns from it.
;   7 how it is: the pieces whose total is not the one they were born with, then the weights at the ceiling (255)
;     shifted 32, or'ed with all the weights it has (to a neighbor), as two words.
;   3 the end: its own fingerprint (every weight and rate, h = (h * 31 + v) mod 2^48), as one word, and it ends.
; A wave wakes each piece once at most and the last starts at step 254 at the latest, so a song lasts at most 256 + n^3
; steps: that is the size of its table of top faces.
;
; Room 0 (1000h bytes):
QUEUE = 100h                    ; its window: one request
MAIL  = 180h                    ; a letter read from its mailbox: who said it, the word
WORD  = 190h                    ; the word it is saying
WHISP = 198h                    ; 1: quiet, it never learns
M48   = 1A0h                    ; 2^48 - 1
NN    = 1A8h                    ; the side n
PP    = 1B0h                    ; its pieces, n^3
N2    = 1B8h                    ; the pieces of a face, n^2
SLEN  = 1C0h                    ; this song: how many greetings
TCUR  = 1C8h                    ; the step
SINK  = 1D0h                    ; the first piece of the top face, n^3 - n^2 (from there on, they answer)
TMAX  = 1D8h                    ; the most steps a song can last: 256 + n^3
ROOMB = 1E0h                    ; its room of tables (0: not born yet)
ANYW  = 1E8h                    ; someone awake this step, in any wave
HAVE  = 1F0h                    ; how big its room of tables is (0: none yet)
NEED  = 1F8h                    ; how big it has to be for this side
SEEDV = 270h                    ; the seed it is born from
SQ    = 278h                    ; 1: this song is only heard (order 6, bit 16)
CONS  = 280h                    ; 1: each piece keeps the total it says to its neighbors (born, bit 9)
HW1   = 288h                    ; (how it is: at the ceiling, all)
HW2   = 290h
; ONLY WHERE THE MELODY GOES (the Capitan, 2026-12-10: "no alimentes innecesariamente todo el cubo, solo las ramas por
; donde circule la melodia, profundidad 1"). Every step used to go through all n^3 pieces eight times, whoever was
; awake. A wave only moves from a piece to its neighbors, so what a step can change is the pieces awake now and the
; ones they push: those two lists are all a step looks at. What it answers and what it learns is the same, bit by
; bit; a song costs what it wakes, not what the cube measures.
AACT  = 298h                    ; the pieces awake now in any wave, a qword each (AUNI says who is in it)
ANEXT = 2A0h                    ; the ones that wake at this step: the list of the next
ATOUCH = 2A8h                   ; the ones some wave pushed at this step (their neighbors, depth 1)
AWOKL = 2B0h                    ; every piece that woke in this song: what the next song has to clean, and who learns
ACTN  = 2B8h                    ; how many in each
TOUCHN = 2C0h
WOKN  = 2C8h
PSLEN = 2D0h                    ; the greetings of the song before (the waves to clean)
FRESH = 2D8h                    ; 0: its tables are to be filled whole at the first song; 2: its room is new; 1: done
LCNT  = 2E0h                    ; learning: which of AWOKL
; RUSSIAN DOLLS (the Capitan, 2026-12-10: "dale un tamano maximo y mete un cubo mas pequeno dentro y otro mas pequeno
; dentro, como las munecas rusas: si con una capacidad no alcanza se abre una frontera mas, hasta que alcance"). It is
; born the largest it can be, and only an inner cube of it is open: the pieces whose x, y and z are all below LIM. The
; dolls share the floor (z = 0: where a thing is said stays where it was when one more opens) and one corner; the top
; face that answers is the layer z = LIM - 1. A closed piece is as one past the edge: nobody tells it anything, nobody
; counts it as a neighbor, nothing is learned towards it. Order 8 opens it to the side in its bits 16..23: nothing is
; born again, and what the inner cube learned stays. Born, it is whole (LIM = n): the school it always was.
LIM   = 2E8h                    ; the side that is open
ASHELL = 2F0h                   ; the doll each piece belongs to: the largest of its x, y, z (a byte each)
AZ    = 2F8h                    ; its layer, z (a byte each)
PTOPW = 300h                    ; the words the answer before took (the ones to clean)
; ANY SHAPE (Yui's five schools, through the Capitan, 2026-12-10: "cuanto puede cambiar el soporte de una
; representacion sin destruir lo que esa representacion conserva"). Order 9 gives it its connections: how many organs
; in its bits 8..31, then two words an organ: its piece and its neighbors 0, 1, 2 (sixteen bits each), then its
; neighbors 3, 4, 5 (FFFFh: none). Every other piece is closed; the open side is 2, so the organs on the layer z = 1
; are the ones that answer (and do not push) and the ones on the layer z = 0 are the rest. Its weights are the ones
; it was born with. At most six neighbors an organ: the engine's, not the shape's.
; THE CUBE, WIRED ANOTHER WAY (the Capitan, 2026-12-10: "con su cubo aplicarle la dispersa, la jerarquica y las demas,
; pero siempre con el cubo: sin cubo no hay Luma"). Order 11 changes only who each piece is next to: how many pieces
; in its bits 8..31 (all of them, in their order from 0), then two words a piece, its six neighbors in 21 bits each
; (three a word; 1FFFFFh: none). The cube stays as it is: its side, its floor, the face that answers, its weights.
; ITS TABLES, THE SIZE OF WHAT IS SUNG (the Capitan, 2026-12-11, asking for a cube of side 100: "no necesitamos todo
; el cubo sino las ramificaciones de la melodia"). Its time already was of what wakes; its memory was not: it kept
; room for 256 waves in every piece (768 bytes a piece) and for the longest song there could be (256 + n^3 steps of
; its top face). Order 5 now says how much is sung: in its bits 10..15, the most greetings a song has (0: 256, as it
; was), and in its bits 40..55, the most steps a song lasts (0: 256 + n^3, as it was). A song with more greetings
; is sung with the first ones; one that lasts longer is cut there: said, not hidden. Its seed is its bits 24..39.
WCAP  = 308h                    ; the most waves (greetings) a song has
; Where each table is, in its room (addresses):
AW    = 200h                    ; weights: piece i, direction d at AW + i*8 + d (one byte each)
ARATE = 208h                    ; one byte per piece
AFT   = 210h                    ; the step each piece first woke at this song, -1 = not this time (a qword each)
ANB   = 218h                    ; neighbors: piece i, direction d at ANB + (i*6 + d)*8, -1 = past the edge
AINP  = 220h                    ; what each piece was told this step, by every wave (a qword each)
AMASK = 228h                    ; which neighbors pushed it this step (bit d = the neighbor in direction d)
ANCNT = 230h                    ; how many neighbors each piece has
AORP  = 238h                    ; whether any wave pushed it this step
AUNI  = 240h                    ; awake now in any wave; then, who wakes
ANOW  = 248h                    ; wave w, piece i: awake now (ANOW + w*n^3 + i, one byte, 256 waves)
AWOKE = 250h                    ; wave w, piece i: ever woke in it
APUSH = 258h                    ; wave w, piece i: it pushed it this step
ATOP  = 260h                    ; the top face of step t: ATOP + t*n^2 + j
ABORN = 268h                    ; what each piece says to its neighbors in all, as it was born (a qword each)
SONG  = 400h                    ; this song: the pieces of each greeting (a qword each, 256)
include '../../escalon0/janax.inc'
jfirst j1, 1000h               ; first order: room 0

jldi j1, 1                      ; 2^48 - 1
jldi j2, 48
jshl j1, j1, j2
jldi j2, 1
jsub j1, j1, j2
jldi j2, 0
jst j1, j2, M48
jst j2, j2, ROOMB
jst j2, j2, HAVE

jldi j15, 1                     ; it listens until the end
jwhile j15
  jcall0 j13, hear              ; the order, as a word (sleeping until it comes, costing nothing)
  jld j2, j13, MAIL + 8
  jldi j1, 0FFh
  jand j1, j2, j1
  jldi j3, 5
  jsub j3, j1, j3
  jjz j3, c_born
  jldi j3, 7
  jsub j3, j1, j3
  jjz j3, c_how
  jldi j3, 8
  jsub j3, j1, j3
  jjz j3, c_open
  jldi j3, 9
  jsub j3, j1, j3
  jjz j3, c_shape
  jldi j3, 11
  jsub j3, j1, j3
  jjz j3, c_wire
  jldi j3, 6
  jsub j3, j1, j3
  jjnz j3, c_end
  jldi j3, 16                   ; order 6: bit 16 = this song only heard, not learned (the will asks what it remembers)
  jshr j4, j2, j3
  jldi j3, 1
  jand j4, j4, j3
  jldi j13, 0
  jst j4, j13, SQ
  jldi j3, 8                    ; how many greetings in bits 8..15, then one word per greeting
  jshr j4, j2, j3
  jldi j3, 0FFh
  jand j4, j4, j3
  jldi j13, 0
  jst j4, j13, SLEN
  jldi j5, 0
  jwhile j4
    jcall0 j13, hear
    jld j2, j13, MAIL + 8
    jst j2, j5, SONG
    jldi j3, 8
    jadd j5, j5, j3
    jldi j3, 1
    jsub j4, j4, j3
  jwend
  jldi j13, 0                   ; (more greetings than it has waves for: the first ones)
  jld j4, j13, SLEN
  jld j5, j13, WCAP
  jsub j6, j5, j4
  jldi j7, 63
  jsar j6, j6, j7
  jjz j6, c_fit
  jst j5, j13, SLEN
c_fit:
  jcall sing
  jcall answer
  jjmp c_next
c_born:
  jcall born
  jjmp c_next
c_wire:                         ; order 11: its cube wired another way (see THE CUBE, WIRED ANOTHER WAY)
  jldi j3, 8
  jshr j4, j2, j3
  jldi j13, 0
  jst j4, j13, HW2              ; how many pieces are left
  jst j13, j13, ANYW            ; the piece
cw_l:
  jldi j13, 0
  jld j4, j13, HW2
  jjz j4, c_next
  jldi j3, 1
  jsub j4, j4, j3
  jst j4, j13, HW2
  jcall0 j13, hear
  jld j2, j13, MAIL + 8
  jst j2, j13, HW1
  jcall0 j13, hear
  jld j5, j13, MAIL + 8
  jld j2, j13, HW1
  jldi j6, 1                    ; (twenty-one ones)
  jldi j7, 21
  jshl j6, j6, j7
  jldi j7, 1
  jsub j6, j6, j7
  jld j1, j13, ANYW
  jldi j8, 48
  jmul j8, j1, j8
  jld j9, j13, ANB
  jadd j8, j8, j9
  jldi j10, 0
  jldi j11, 21
  jldi j12, 6
cw_n:
  jand j9, j2, j6
  jsub j14, j9, j6
  jjnz j14, cw_has
  jldi j9, 0FFFFh
  jjmp cw_put
cw_has:
  jldi j14, 1
  jadd j10, j10, j14
cw_put:
  jst j9, j8, 0
  jldi j14, 8
  jadd j8, j8, j14
  jshr j2, j2, j11
  jldi j14, 1
  jsub j12, j12, j14
  jldi j14, 3
  jsub j14, j12, j14
  jjnz j14, cw_k
  jadd j2, j5, j13
cw_k:
  jjnz j12, cw_n
  jldi j14, 0
  jld j9, j13, ANCNT
  jadd j9, j9, j1
  jstb j10, j9, 0
  jldi j9, 1
  jadd j1, j1, j9
  jst j1, j13, ANYW
  jjmp cw_l
c_shape:                        ; order 9: its connections (see ANY SHAPE)
  jldi j3, 8
  jshr j4, j2, j3
  jldi j13, 0
  jst j4, j13, HW2              ; how many organs
  jld j1, j13, ASHELL           ; every piece closed
  jld j2, j13, PP
  jldi j3, 255
  jcall0 j13, fillb
  jldi j3, 2
  jst j3, j13, LIM
cs_l:
  jldi j13, 0
  jld j4, j13, HW2
  jjz j4, c_next
  jldi j3, 1
  jsub j4, j4, j3
  jst j4, j13, HW2
  jcall0 j13, hear
  jld j2, j13, MAIL + 8
  jst j2, j13, HW1              ; its piece and three neighbors
  jcall0 j13, hear
  jld j5, j13, MAIL + 8         ; the other three
  jld j2, j13, HW1
  jldi j6, 1                    ; (sixteen ones)
  jldi j7, 16
  jshl j6, j6, j7
  jldi j7, 1
  jsub j6, j6, j7
  jand j1, j2, j6               ; the piece
  jld j8, j13, ASHELL
  jadd j8, j8, j1
  jstb j13, j8, 0               ; open
  jldi j8, 48
  jmul j8, j1, j8
  jld j9, j13, ANB
  jadd j8, j8, j9               ; its six places
  jldi j10, 0                   ; how many it has
  jldi j11, 16
  jshr j2, j2, j11
  jldi j12, 6
cs_n:
  jand j9, j2, j6
  jsub j14, j9, j6
  jjnz j14, cs_has
  jldi j9, 0FFFFh               ; none
  jjmp cs_put
cs_has:
  jldi j14, 1
  jadd j10, j10, j14
cs_put:
  jst j9, j8, 0
  jldi j14, 8
  jadd j8, j8, j14
  jshr j2, j2, j11
  jldi j14, 1
  jsub j12, j12, j14
  jldi j14, 3
  jsub j14, j12, j14
  jjnz j14, cs_k
  jadd j2, j5, j13              ; (the other three)
cs_k:
  jjnz j12, cs_n
  jldi j14, 0
  jld j9, j13, ANCNT
  jadd j9, j9, j1
  jstb j10, j9, 0
  jjmp cs_l
c_open:                         ; order 8: open to the side in bits 16..23 (2 at least, its whole side at most)
  jldi j3, 16
  jshr j4, j2, j3
  jldi j3, 0FFh
  jand j4, j4, j3
  jldi j13, 0
  jldi j3, 2
  jsub j5, j4, j3
  jjnn j5, co_1
  jadd j4, j3, j13
co_1:
  jld j3, j13, NN
  jsub j5, j3, j4
  jjnn j5, co_2
  jadd j4, j3, j13
co_2:
  jst j4, j13, LIM
  jjmp c_next
c_how:
  jcall how
  jjmp c_next
c_end:
  jcall0 j13, fingerprint       ; the end: its fingerprint, as one word
  jst j0, j13, WORD
  jcall say
  jhalt
c_next:
jwend
jhalt

; Born from the order in j2: quiet if bit 8, side in bits 16..23, seed in bits 24... Its room of tables is built to the
; measure of n (the one before, if any, destroyed); every weight = (seed >> 16) mod 256 with
; seed = (seed * 1103515245 + 12345) mod 2^31, in order; every rate 20; the neighbors. Uses j1-j14.
born:
  jldi j3, 8
  jshr j1, j2, j3
  jldi j3, 1
  jand j1, j1, j3
  jldi j13, 0
  jst j1, j13, WHISP
  jldi j3, 9
  jshr j1, j2, j3
  jldi j3, 1
  jand j1, j1, j3
  jst j1, j13, CONS
  jldi j3, 16
  jshr j1, j2, j3
  jldi j3, 0FFh
  jand j1, j1, j3
  jst j1, j13, NN
  jmul j4, j1, j1
  jst j4, j13, N2
  jmul j5, j4, j1
  jst j5, j13, PP
  jsub j6, j5, j4
  jst j6, j13, SINK
  jldi j6, 256
  jadd j6, j6, j5
  jst j6, j13, TMAX
  jldi j3, 24
  jshr j3, j2, j3
  jldi j1, 1                    ; (sixteen ones)
  jldi j6, 16
  jshl j1, j1, j6
  jldi j6, 1
  jsub j1, j1, j6
  jand j3, j3, j1
  jst j3, j13, SEEDV
  jldi j3, 40                   ; the most steps of a song, if it is said
  jshr j3, j2, j3
  jand j3, j3, j1
  jjz j3, b_t
  jst j3, j13, TMAX
b_t:
  jldi j3, 10                   ; the most waves, if it is said
  jshr j3, j2, j3
  jldi j1, 3Fh
  jand j3, j3, j1
  jjnz j3, b_w
  jldi j3, 256
b_w:
  jst j3, j13, WCAP
  jldi j13, 0                   ; where each table goes (j7 = the size so far); a byte per piece rounded to 8
  jld j5, j13, PP
  jldi j3, 7
  jadd j8, j5, j3
  jldi j3, 0FFF8h
  jand j8, j8, j3               ; one byte per piece, rounded
  jldi j3, 3
  jshl j9, j5, j3               ; one qword per piece
  jldi j7, 0
  jst j7, j13, AW
  jadd j7, j7, j9
  jst j7, j13, ARATE
  jadd j7, j7, j8
  jst j7, j13, AFT
  jadd j7, j7, j9
  jst j7, j13, ANB
  jldi j3, 6
  jmul j3, j9, j3
  jadd j7, j7, j3
  jst j7, j13, AINP
  jadd j7, j7, j9
  jst j7, j13, AMASK
  jadd j7, j7, j8
  jst j7, j13, ANCNT
  jadd j7, j7, j8
  jst j7, j13, AORP
  jadd j7, j7, j8
  jst j7, j13, AUNI
  jadd j7, j7, j8
  jst j7, j13, ANOW
  jld j3, j13, WCAP
  jmul j3, j8, j3               ; its waves
  jadd j7, j7, j3
  jst j7, j13, AWOKE
  jadd j7, j7, j3
  jst j7, j13, APUSH
  jadd j7, j7, j3
  jst j7, j13, ATOP             ; (the top faces, a bit each: step t, top piece j at bit t * n^2 + j, as it answers)
  jld j3, j13, TMAX
  jld j4, j13, N2
  jmul j3, j3, j4
  jldi j4, 63
  jadd j3, j3, j4
  jldi j4, 6
  jshr j3, j3, j4
  jldi j4, 3
  jshl j3, j3, j4
  jadd j7, j7, j3
  jst j7, j13, ABORN
  jadd j7, j7, j9
  jst j7, j13, AACT             ; (its four lists: a qword per piece each)
  jadd j7, j7, j9
  jst j7, j13, ANEXT
  jadd j7, j7, j9
  jst j7, j13, ATOUCH
  jadd j7, j7, j9
  jst j7, j13, AWOKL
  jadd j7, j7, j9
  jst j7, j13, ASHELL           ; (its dolls: a byte per piece each)
  jadd j7, j7, j8
  jst j7, j13, AZ
  jst j13, j13, FRESH
  jst j13, j13, WOKN
  jst j13, j13, PTOPW
  jld j3, j13, NN
  jst j3, j13, LIM              ; born whole
  jadd j11, j7, j8              ; all of it. A child's request for memory waits for its mother's signature, so it
  jldi j1, 0                    ; asks her: it says how much it needs (0: the room it has is enough) and she builds
  jst j11, j1, NEED             ; the room and moves it here (request 23); it takes it (request 25) when she says so
  jld j2, j1, HAVE
  jsub j2, j2, j11
  jldi j3, 63
  jsar j2, j2, j3
  jldi j12, 0
  jjz j2, b_say
  jadd j12, j11, j1
b_say:
  jst j12, j1, WORD
  jcall0 j1, say
  jld j12, j1, WORD
  jjz j12, b_kept
  jcall hear                    ; she says it is here
  jldi j10, 25
  jcall0 j1, ask
  jst j13, j1, ROOMB
  jld j2, j1, NEED
  jst j2, j1, HAVE
  jldi j2, 2                    ; (a new room: see A NEW ROOM IS CLEAN)
  jst j2, j1, FRESH
b_kept:
  jldi j1, 0
  jld j13, j1, ROOMB
  jldi j2, AW                   ; every table: its place in the room
  jldi j3, 14
  jwhile j3
    jld j4, j2, 0
    jadd j4, j4, j13
    jst j4, j2, 0
    jldi j4, 8
    jadd j2, j2, j4
    jldi j4, 1
    jsub j3, j3, j4
  jwend
  jldi j2, AACT                 ; and its four lists
  jldi j3, 4
  jwhile j3
    jld j4, j2, 0
    jadd j4, j4, j13
    jst j4, j2, 0
    jldi j4, 8
    jadd j2, j2, j4
    jldi j4, 1
    jsub j3, j3, j4
  jwend
  jldi j2, ASHELL               ; and its dolls
  jldi j3, 2
  jwhile j3
    jld j4, j2, 0
    jadd j4, j4, j13
    jst j4, j2, 0
    jldi j4, 8
    jadd j2, j2, j4
    jldi j4, 1
    jsub j3, j3, j4
  jwend

  jldi j13, 0                   ; the neighbors of every piece: +x, -x, +y, -y, +z, -z
  jld j2, j13, PP
  jldi j1, 0
  jwhile j2
    jldi j13, 0
    jld j3, j13, NN
    jdiv j4, j1, j3
    jmul j5, j4, j3
    jsub j5, j1, j5             ; x
    jdiv j6, j4, j3
    jmul j7, j6, j3
    jsub j6, j4, j7             ; y
    jld j7, j13, N2
    jdiv j7, j1, j7             ; z
    jldi j4, 48
    jmul j4, j1, j4
    jld j9, j13, ANB
    jadd j4, j4, j9             ; where its neighbors go
    jldi j10, 0                 ; how many
    jldi j9, 1
    jsub j11, j3, j9            ; n - 1
    jsub j8, j5, j11            ; +x: none if x = n - 1
    jldi j12, 1
    jcall nb_set
    jadd j8, j5, j9             ; -x: none if x = 0 (j8 = x)
    jsub j8, j8, j9
    jldi j12, 0FFFFh
    jcall nb_set
    jsub j8, j6, j11            ; +y
    jadd j12, j3, j9
    jsub j12, j12, j9
    jcall nb_set
    jadd j8, j6, j9             ; -y
    jsub j8, j8, j9
    jldi j12, 0
    jsub j12, j12, j3
    jcall nb_set
    jsub j8, j7, j11            ; +z
    jld j12, j13, N2
    jcall nb_set
    jadd j8, j7, j9             ; -z
    jsub j8, j8, j9
    jld j12, j13, N2
    jldi j9, 0
    jsub j12, j9, j12
    jcall nb_set
    jld j9, j13, ANCNT
    jadd j9, j9, j1
    jstb j10, j9, 0
    jadd j9, j5, j13            ; its doll: the largest of x, y, z; and its layer
    jsub j10, j9, j6
    jjnn j10, nb_s1
    jadd j9, j6, j13
  nb_s1:
    jsub j10, j9, j7
    jjnn j10, nb_s2
    jadd j9, j7, j13
  nb_s2:
    jld j10, j13, ASHELL
    jadd j10, j10, j1
    jstb j9, j10, 0
    jld j10, j13, AZ
    jadd j10, j10, j1
    jstb j7, j10, 0
    jldi j9, 1
    jadd j1, j1, j9
    jsub j2, j2, j9
  jwend

  jldi j13, 0                   ; the weights and rates, from the seed
  jld j3, j13, SEEDV
  jldi j4, 41C6h
  jshi j4, 4E6Dh                ; 1103515245
  jldi j5, 7FFFh
  jshi j5, 0FFFFh               ; 2^31 - 1
  jld j7, j13, AW
  jld j10, j13, ARATE
  jld j2, j13, PP
  jwhile j2
    jldi j8, 6
    jwhile j8
      jmul j3, j3, j4
      jldi j6, 3039h            ; 12345
      jadd j3, j3, j6
      jand j3, j3, j5
      jldi j6, 16
      jshr j9, j3, j6
      jldi j6, 0FFh
      jand j9, j9, j6
      jstb j9, j7, 0
      jldi j6, 1
      jadd j7, j7, j6
      jsub j8, j8, j6
    jwend
    jldi j6, 2                  ; the 7th and 8th byte of the piece: unused
    jadd j7, j7, j6
    jldi j6, 20                 ; its rate
    jstb j6, j10, 0
    jldi j6, 1
    jadd j10, j10, j6
    jsub j2, j2, j6
  jwend
  jldi j1, 0                    ; what each piece says in all, as it was born
  jldi j13, 0
  jld j2, j13, PP
  jwhile j2
    jcall0 j13, total
    jld j3, j13, ABORN
    jldi j4, 3
    jshl j4, j1, j4
    jadd j3, j3, j4
    jst j6, j3, 0
    jldi j3, 1
    jadd j1, j1, j3
    jsub j2, j2, j3
  jwend
  jret

; What piece j1 says to its neighbors in all -> j6; j3 its weights, j4 its neighbors. Uses j3-j8, j13, j14.
total:
  jldi j13, 0
  jld j3, j13, AW
  jldi j4, 3
  jshl j4, j1, j4
  jadd j3, j3, j4
  jldi j4, 48
  jmul j4, j1, j4
  jld j5, j13, ANB
  jadd j4, j4, j5
  jldi j6, 0
  jldi j7, 0
  jwhile j8
    jldi j8, 3
    jshl j8, j7, j8
    jadd j8, j8, j4
    jld j8, j8, 0
    jldi j14, 63
    jsar j14, j8, j14
    jjnz j14, tt_next
    jadd j8, j3, j7
    jldb j8, j8, 0
    jadd j6, j6, j8
  tt_next:
    jldi j8, 1
    jadd j7, j7, j8
  jwcheck
    jldi j8, 6
    jsub j8, j7, j8
  jwend
tt_done:
  jret

; Piece j1 keeps its total (conserve_piece in modelo.pl, Capitan 2026-11-05: "the ceiling that adjusts itself"): if
; what it says in all is not what it said when born, each weight becomes w * born / now (rounded, at most 255), and
; what is left over goes one by one to the weights that can take it, in order. Uses j3-j14 (keeps j1, j2).
conserve:
  jcall0 j13, total
  jld j5, j13, ABORN
  jldi j8, 3
  jshl j8, j1, j8
  jadd j5, j5, j8
  jld j5, j5, 0                 ; born
  jjz j6, cv_done
  jsub j8, j6, j5
  jjz j8, cv_done
  jadd j9, j5, j13              ; left
  jldi j7, 0
  jwhile j8
    jldi j8, 3
    jshl j8, j7, j8
    jadd j8, j8, j4
    jld j8, j8, 0
    jldi j14, 63
    jsar j14, j8, j14
    jjnz j14, cv_an
    jadd j10, j3, j7
    jldb j11, j10, 0
    jmul j11, j11, j5
    jldi j12, 1
    jshr j12, j6, j12
    jadd j11, j11, j12
    jdiv j11, j11, j6
    jldi j12, 255
    jsub j12, j12, j11
    jldi j14, 63
    jsar j12, j12, j14
    jjz j12, cv_a1
    jldi j11, 255
  cv_a1:
    jstb j11, j10, 0
    jsub j9, j9, j11
  cv_an:
    jldi j8, 1
    jadd j7, j7, j8
  jwcheck
    jldi j8, 6
    jsub j8, j7, j8
  jwend
cv_b0:
  jldi j7, 0
  jwhile j9
    jldi j8, 6
    jsub j8, j7, j8
    jjz j8, cv_done
    jldi j8, 3
    jshl j8, j7, j8
    jadd j8, j8, j4
    jld j8, j8, 0
    jldi j14, 63
    jsar j14, j8, j14
    jjnz j14, cv_bn
    jadd j10, j3, j7
    jldb j11, j10, 0
    jldi j14, 63
    jsar j12, j9, j14           ; -1 if left < 0
    jjnz j12, cv_down
    jldi j12, 1
    jadd j11, j11, j12
    jldi j12, 255
    jsub j12, j12, j11
    jsar j12, j12, j14
    jjnz j12, cv_bn             ; (past 255: this one cannot)
    jstb j11, j10, 0
    jldi j12, 1
    jsub j9, j9, j12
    jjmp cv_bn
  cv_down:
    jjz j11, cv_bn              ; (below 0: this one cannot)
    jldi j12, 1
    jsub j11, j11, j12
    jstb j11, j10, 0
    jadd j9, j9, j12
  cv_bn:
    jldi j8, 1
    jadd j7, j7, j8
  jwend
cv_done:
  jret

; Order 7: how it is. The pieces whose total is not the one they were born with (one word), then its weights at the
; ceiling shifted 32, or'ed with how many weights it has (one word). Uses j1-j14.
how:
  jldi j1, 0
  jldi j9, 0                    ; off their total
  jldi j10, 0                   ; at 255
  jldi j11, 0                   ; all
  jldi j13, 0
  jld j2, j13, PP
  jwhile j2
    jcall0 j13, total
    jld j5, j13, ABORN
    jldi j8, 3
    jshl j8, j1, j8
    jadd j5, j5, j8
    jld j5, j5, 0
    jsub j5, j5, j6
    jjz j5, hw_on
    jldi j5, 1
    jadd j9, j9, j5
  hw_on:
    jldi j7, 0
    jwhile j8
      jldi j8, 3
      jshl j8, j7, j8
      jadd j8, j8, j4
      jld j8, j8, 0
      jldi j14, 63
      jsar j14, j8, j14
      jjnz j14, hw_dn
      jldi j8, 1
      jadd j11, j11, j8
      jadd j8, j3, j7
      jldb j8, j8, 0
      jldi j14, 255
      jsub j8, j8, j14
      jjnz j8, hw_dn
      jldi j8, 1
      jadd j10, j10, j8
    hw_dn:
      jldi j8, 1
      jadd j7, j7, j8
    jwcheck
      jldi j8, 6
      jsub j8, j7, j8
    jwend
  hw_dd:
    jldi j3, 1
    jadd j1, j1, j3
    jsub j2, j2, j3
  jwend
  jldi j13, 0
  jst j9, j13, WORD
  jst j10, j13, HW1
  jst j11, j13, HW2
  jcall0 j13, say
  jld j2, j13, HW1
  jldi j3, 32
  jshl j2, j2, j3
  jld j3, j13, HW2
  jor j2, j2, j3
  jst j2, j13, WORD
  jcall say
  jret

; Direction slot j4 of piece j1: none (-1) if j8 = 0, else the piece j1 + j12 (and one more neighbor in j10). Then the
; next slot. Uses j14.
nb_set:
  jjz j8, nb_edge
  jadd j14, j1, j12
  jst j14, j4, 0
  jldi j14, 1
  jadd j10, j10, j14
  jjmp nb_next
nb_edge:
  jldi j14, 0FFFFh
  jst j14, j4, 0
nb_next:
  jldi j14, 8
  jadd j4, j4, j14
  jret

; j2 bytes from address j1 set to j3. Uses j1, j2, j14.
fillb:
  jwhile j2
    jstb j3, j1, 0
    jldi j14, 1
    jadd j1, j1, j14
    jsub j2, j2, j14
  jwend
  jret

; j2 qwords from address j1 set to j3. Uses j1, j2, j14.
fillq:
  jwhile j2
    jst j3, j1, 0
    jldi j14, 8
    jadd j1, j1, j14
    jldi j14, 1
    jsub j2, j2, j14
  jwend
  jret

; Wave t starts if the song has a greeting at step t (TCUR < SLEN): its 3 pieces, awake and woken in it. Uses j5-j9,
; j13.
press:
  jldi j13, 0
  jld j6, j13, TCUR
  jld j7, j13, SLEN
  jsub j7, j6, j7
  jldi j8, 63
  jsar j7, j7, j8
  jjz j7, p_done                ; no greeting left
  jldi j8, 3
  jshl j8, j6, j8
  jld j5, j8, SONG              ; its pieces
  jld j7, j13, PP
  jmul j7, j7, j6
  jld j8, j13, ANOW
  jadd j8, j8, j7               ; this wave's row
  jld j9, j13, AWOKE
  jadd j9, j9, j7
  jldi j6, 3
  jwhile j6
    jldi j7, 1                  ; 0FFFFh
    jldi j13, 16
    jshl j7, j7, j13
    jldi j13, 1
    jsub j7, j7, j13
    jand j7, j5, j7             ; the piece
    jadd j13, j8, j7
    jldi j14, 1
    jstb j14, j13, 0
    jadd j13, j9, j7
    jstb j14, j13, 0
    jldi j13, 0                 ; (and it is one of the awake now, once)
    jld j10, j13, AUNI
    jadd j10, j10, j7
    jldb j11, j10, 0
    jjnz j11, p_in
    jstb j14, j10, 0
    jld j10, j13, ACTN
    jld j11, j13, AACT
    jldi j12, 3
    jshl j12, j10, j12
    jadd j11, j11, j12
    jst j7, j11, 0
    jadd j10, j10, j14
    jst j10, j13, ACTN
  p_in:
    jldi j13, 16
    jshr j5, j5, j13
    jsub j6, j6, j14
  jwend
p_done:
  jret

; One song: its SLEN greetings (SONG) go in, one per step, each a wave; their pushes add up; the top face of each step
; is kept (ATOP) and the shape learns from it. Uses j1-j14.
; A NEW ROOM IS CLEAN (the Capitan, 2026-12-11: her school of every day of side 100, "se usa lo que se necesita").
; Every room the engine builds is new memory, all zeros, and the host gives it a page only when it is written
; (ambientes.inc, box_new). So in a new room only what is not zero is written: the step each piece first woke, -1.
; Filling the rest with zeros wrote it all, and a cube of side 100 with its 256 waves and its longest song wrote some
; 2 GB that no song touches while its doll is small. A room it keeps (born again, as big) is filled whole, as before.
sing:
  jldi j13, 0
  jld j1, j13, FRESH
  jldi j2, 1
  jsub j2, j1, j2
  jjz j2, sg_part
  jld j1, j13, AFT              ; the first song: what is not zero, and every table whole if its room is not new
  jld j2, j13, PP
  jldi j3, 0FFFFh
  jcall0 j13, fillq
  jldi j13, 0
  jld j1, j13, FRESH
  jjnz j1, sg_new
  jld j1, j13, ANOW
  jld j2, j13, PP
  jld j3, j13, WCAP
  jmul j2, j2, j3
  jldi j3, 0
  jcall0 j13, fillb
  jld j1, j13, AWOKE
  jld j2, j13, PP
  jld j3, j13, WCAP
  jmul j2, j2, j3
  jldi j3, 0
  jcall0 j13, fillb
  jld j1, j13, APUSH
  jld j2, j13, PP
  jld j3, j13, WCAP
  jmul j2, j2, j3
  jldi j3, 0
  jcall0 j13, fillb
  jld j1, j13, AINP
  jld j2, j13, PP
  jldi j3, 0
  jcall0 j13, fillq
  jld j1, j13, AMASK
  jld j2, j13, PP
  jldi j3, 0
  jcall0 j13, fillb
  jld j1, j13, AORP
  jld j2, j13, PP
  jldi j3, 0
  jcall0 j13, fillb
  jld j1, j13, AUNI
  jld j2, j13, PP
  jldi j3, 0
  jcall0 j13, fillb
  jld j1, j13, ATOP             ; (and its answers)
  jld j2, j13, TMAX
  jld j3, j13, N2
  jmul j2, j2, j3
  jldi j3, 63
  jadd j2, j2, j3
  jldi j3, 6
  jshr j2, j2, j3
  jldi j3, 0
  jcall0 j13, fillq
sg_new:
  jldi j13, 0
  jst j13, j13, PTOPW
  jldi j1, 1
  jst j1, j13, FRESH
  jjmp sg_go
sg_part:                        ; what the song before left: only the pieces that woke in it, in the waves it had
  jldi j13, 0
  jld j1, j13, AWOKL
  jld j2, j13, WOKN
sg_p:
  jjz j2, sg_go
  jld j5, j1, 0                 ; the piece
  jldi j3, 3
  jshl j3, j5, j3
  jld j4, j13, AFT
  jadd j3, j3, j4
  jldi j4, 0FFFFh
  jst j4, j3, 0                 ; it did not wake
  jld j3, j13, AUNI
  jadd j3, j3, j5
  jstb j13, j3, 0
  jld j6, j13, PSLEN            ; in every wave of that song
  jld j7, j13, ANOW
  jadd j7, j7, j5
  jld j8, j13, AWOKE
  jadd j8, j8, j5
  jld j9, j13, PP
sg_w:
  jjz j6, sg_n
  jstb j13, j7, 0
  jstb j13, j8, 0
  jadd j7, j7, j9
  jadd j8, j8, j9
  jldi j3, 1
  jsub j6, j6, j3
  jjmp sg_w
sg_n:
  jldi j3, 8
  jadd j1, j1, j3
  jldi j3, 1
  jsub j2, j2, j3
  jjmp sg_p
sg_go:
  jldi j13, 0
  jld j1, j13, ATOP             ; (the answer before, cleaned: only the words it took)
  jld j2, j13, PTOPW
  jldi j3, 0
  jcall0 j13, fillq
  jst j13, j13, WOKN
  jst j13, j13, ACTN
  jst j13, j13, TCUR
  jld j1, j13, SLEN
  jst j1, j13, PSLEN
  jcall press
s_step:
  jldi j13, 0                   ; someone awake now, in any wave
  jld j4, j13, ACTN
  jst j4, j13, ANYW
  jjnz j4, s_go
  jld j5, j13, TCUR             ; or greetings still to come (t < SLEN - 1)
  jld j6, j13, SLEN
  jldi j7, 1
  jsub j6, j6, j7
  jsub j5, j5, j6
  jldi j7, 63
  jsar j5, j5, j7
  jjz j5, s_done
s_go:
  jld j6, j13, TCUR             ; (a song that lasts longer than it has room for is cut here)
  jld j7, j13, TMAX
  jsub j7, j6, j7
  jldi j8, 63
  jsar j7, j7, j8
  jjz j7, s_done
  jld j6, j13, TCUR             ; this step's top face (to answer): the layer z = LIM - 1 of the open doll
  jld j7, j13, N2
  jmul j9, j6, j7
  jld j4, j13, LIM
  jldi j10, 1
  jsub j4, j4, j10              ; (j4 = that layer)
  jmul j2, j4, j7
  jsub j9, j9, j2               ; (a piece i of it is the bit j9 + i)
  jld j1, j13, AACT             ; each one awake now: on the top face it answers; awake for the first time, noted
  jld j3, j13, ACTN
sx_a:
  jjz j3, sx_ad
  jld j5, j1, 0
  jld j7, j13, AZ
  jadd j7, j7, j5
  jldb j7, j7, 0
  jsub j7, j7, j4
  jjnz j7, sx_low
  jadd j8, j9, j5               ; on the top face: its bit
  jldi j10, 6
  jshr j11, j8, j10
  jldi j10, 3
  jshl j11, j11, j10
  jld j12, j13, ATOP
  jadd j11, j11, j12
  jldi j10, 63
  jand j8, j8, j10
  jldi j10, 1
  jshl j10, j10, j8
  jld j12, j11, 0
  jor j12, j12, j10
  jst j12, j11, 0
sx_low:
  jldi j10, 3
  jshl j10, j5, j10
  jld j11, j13, AFT
  jadd j10, j10, j11
  jld j11, j10, 0
  jldi j12, 1
  jadd j11, j11, j12
  jjnz j11, sx_seen
  jst j6, j10, 0                ; the step it first woke at
  jld j11, j13, WOKN
  jld j12, j13, AWOKL
  jldi j10, 3
  jshl j10, j11, j10
  jadd j12, j12, j10
  jst j5, j12, 0
  jldi j10, 1
  jadd j11, j11, j10
  jst j11, j13, WOKN
sx_seen:
  jldi j10, 8
  jadd j1, j1, j10
  jldi j10, 1
  jsub j3, j3, j10
  jjmp sx_a
sx_ad:
  jst j13, j13, TOUCHN          ; each wave pushes: its awake pieces (not the top face) tell their neighbors that did
  jldi j15, 0                   ; not wake in it yet
sx_w:
  jldi j13, 0
  jld j1, j13, SLEN
  jsub j1, j15, j1
  jjz j1, w_done
  jld j1, j13, PP
  jmul j1, j1, j15
  jst j1, j13, WORD             ; this wave's place in its rows, kept here a moment
  jld j2, j13, AACT
  jld j3, j13, ACTN
sx_i:
  jjz j3, sx_id
  jld j5, j2, 0                 ; piece i
  jld j7, j13, AZ
  jadd j7, j7, j5
  jldb j7, j7, 0
  jld j8, j13, LIM
  jsub j7, j8, j7
  jldi j8, 1
  jsub j7, j7, j8
  jjz j7, sx_in                 ; the top face does not push
  jld j7, j13, ANOW
  jld j8, j13, WORD
  jadd j7, j7, j8
  jadd j7, j7, j5
  jldb j7, j7, 0
  jjz j7, sx_in                 ; not awake in this wave
  jldi j10, 0                   ; direction d
  jldi j7, 48
  jmul j11, j5, j7
  jld j7, j13, ANB
  jadd j11, j11, j7             ; its neighbors
  jldi j7, 3
  jshl j12, j5, j7
  jld j7, j13, AW
  jadd j12, j12, j7             ; what it says to them
sx_d:
  jld j7, j11, 0                ; the neighbor
  jldi j8, 63
  jsar j8, j7, j8
  jjnz j8, sx_dn                ; past the edge
  jld j8, j13, ASHELL
  jadd j8, j8, j7
  jldb j8, j8, 0
  jld j9, j13, LIM
  jsub j8, j8, j9
  jldi j9, 63
  jsar j8, j8, j9
  jjz j8, sx_dn                 ; in a doll that is not open yet
  jld j8, j13, AWOKE
  jld j9, j13, WORD
  jadd j8, j8, j9
  jadd j8, j8, j7
  jldb j8, j8, 0
  jjnz j8, sx_dn                ; it woke in this wave already
  jldb j6, j12, 0               ; what it says to it
  jldi j8, 3
  jshl j8, j7, j8
  jld j9, j13, AINP
  jadd j8, j8, j9
  jld j9, j8, 0
  jadd j9, j9, j6
  jst j9, j8, 0
  jldi j8, 1                    ; from which side: 1 << (d xor 1)
  jxor j6, j10, j8
  jshl j6, j8, j6
  jld j9, j13, AMASK
  jadd j9, j9, j7
  jldb j4, j9, 0
  jor j4, j4, j6
  jstb j4, j9, 0
  jld j9, j13, APUSH            ; this wave pushed it
  jld j4, j13, WORD
  jadd j9, j9, j4
  jadd j9, j9, j7
  jstb j8, j9, 0
  jld j9, j13, AORP             ; pushed by some wave: one of the touched, once
  jadd j9, j9, j7
  jldb j4, j9, 0
  jjnz j4, sx_dn
  jstb j8, j9, 0
  jld j4, j13, TOUCHN
  jld j9, j13, ATOUCH
  jldi j6, 3
  jshl j6, j4, j6
  jadd j9, j9, j6
  jst j7, j9, 0
  jadd j4, j4, j8
  jst j4, j13, TOUCHN
sx_dn:
  jldi j8, 1
  jadd j10, j10, j8
  jldi j8, 8
  jadd j11, j11, j8
  jldi j8, 1
  jadd j12, j12, j8
  jldi j8, 6
  jsub j8, j10, j8
  jjnz j8, sx_d
sx_in:
  jldi j8, 8
  jadd j2, j2, j8
  jldi j8, 1
  jsub j3, j3, j8
  jjmp sx_i
sx_id:
  jldi j8, 1
  jadd j15, j15, j8
  jjmp sx_w
w_done:
  jldi j13, 0                   ; the ones awake now are not awake at the next step, unless they wake again below
  jld j1, j13, AACT
  jld j3, j13, ACTN
  jld j2, j13, AUNI
sx_c:
  jjz j3, sx_cd
  jld j5, j1, 0
  jadd j5, j5, j2
  jstb j13, j5, 0
  jldi j8, 8
  jadd j1, j1, j8
  jldi j8, 1
  jsub j3, j3, j8
  jjmp sx_c
sx_cd:
  jld j1, j13, ATOUCH           ; who wakes: pushed by some wave, told 100 in all, and in harmony
  jld j2, j13, TOUCHN
sx_u:
  jjz j2, sx_ud
  jld j4, j1, 0                 ; the piece
  jldi j9, 0
  jld j6, j13, AINP
  jldx j7, j6, j4
  jldi j8, 100
  jsub j7, j7, j8
  jldi j8, 63
  jsar j7, j7, j8
  jjnz j7, sx_us                ; told less than 100
  jld j5, j13, AMASK            ; harmony: 2 * (neighbors that pushed it) <= its neighbors
  jadd j5, j5, j4
  jldb j7, j5, 0
  jldi j8, 0
  jldi j10, 6
sx_h:
  jldi j11, 1
  jand j12, j7, j11
  jadd j8, j8, j12
  jshr j7, j7, j11
  jsub j10, j10, j11
  jjnz j10, sx_h
  jadd j8, j8, j8
  jldi j7, 0                    ; its neighbors: the ones in the open doll
  jldi j5, 48
  jmul j5, j4, j5
  jld j10, j13, ANB
  jadd j5, j5, j10
  jldi j10, 6
sx_k:
  jld j11, j5, 0
  jldi j12, 63
  jsar j12, j11, j12
  jjnz j12, sx_kn
  jld j12, j13, ASHELL
  jadd j12, j12, j11
  jldb j12, j12, 0
  jld j11, j13, LIM
  jsub j12, j12, j11
  jldi j11, 63
  jsar j12, j12, j11
  jjz j12, sx_kn
  jldi j11, 1
  jadd j7, j7, j11
sx_kn:
  jldi j11, 8
  jadd j5, j5, j11
  jldi j11, 1
  jsub j10, j10, j11
  jjnz j10, sx_k
  jsub j7, j7, j8
  jldi j8, 63
  jsar j7, j7, j8
  jjnz j7, sx_us                ; drowned out
  jldi j9, 1
sx_us:
  jld j5, j13, AUNI
  jadd j5, j5, j4
  jstb j9, j5, 0
  jldi j8, 8
  jadd j1, j1, j8
  jldi j8, 1
  jsub j2, j2, j8
  jjmp sx_u
sx_ud:
  jldi j15, 0                   ; each wave: the ones awake in it are not any more; the ones it pushed that woke are
sx_v:                           ; its awake ones now, and woken in it
  jldi j13, 0
  jld j1, j13, SLEN
  jsub j1, j15, j1
  jjz j1, sx_vd
  jld j9, j13, PP
  jmul j9, j9, j15              ; this wave's place in its rows
  jld j1, j13, AACT
  jld j3, j13, ACTN
  jld j2, j13, ANOW
  jadd j2, j2, j9
sx_va:
  jjz j3, sx_vt
  jld j5, j1, 0
  jadd j5, j5, j2
  jstb j13, j5, 0
  jldi j8, 8
  jadd j1, j1, j8
  jldi j8, 1
  jsub j3, j3, j8
  jjmp sx_va
sx_vt:
  jld j1, j13, ATOUCH
  jld j3, j13, TOUCHN
  jld j4, j13, APUSH
  jadd j4, j4, j9
  jld j6, j13, AWOKE
  jadd j6, j6, j9
sx_vl:
  jjz j3, sx_vn
  jld j5, j1, 0                 ; the piece
  jld j7, j13, AUNI
  jadd j7, j7, j5
  jldb j7, j7, 0
  jadd j10, j4, j5
  jldb j8, j10, 0
  jstb j13, j10, 0              ; (its push, used)
  jand j8, j8, j7
  jadd j10, j2, j5
  jstb j8, j10, 0
  jadd j10, j6, j5
  jldb j11, j10, 0
  jor j11, j11, j8
  jstb j11, j10, 0
  jldi j8, 8
  jadd j1, j1, j8
  jldi j8, 1
  jsub j3, j3, j8
  jjmp sx_vl
sx_vn:
  jldi j8, 1
  jadd j15, j15, j8
  jjmp sx_v
sx_vd:
  jldi j13, 0                   ; the touched that woke are the awake ones of the next step; what they were told is
  jld j1, j13, ATOUCH           ; forgotten
  jld j3, j13, TOUCHN
  jld j2, j13, ANEXT
  jldi j4, 0
sx_n:
  jjz j3, sx_nd
  jld j5, j1, 0
  jld j7, j13, AUNI
  jadd j7, j7, j5
  jldb j7, j7, 0
  jjz j7, sx_nk
  jldi j8, 3
  jshl j8, j4, j8
  jadd j8, j8, j2
  jst j5, j8, 0
  jldi j8, 1
  jadd j4, j4, j8
sx_nk:
  jldi j8, 3
  jshl j8, j5, j8
  jld j7, j13, AINP
  jadd j8, j8, j7
  jst j13, j8, 0
  jld j7, j13, AMASK
  jadd j7, j7, j5
  jstb j13, j7, 0
  jld j7, j13, AORP
  jadd j7, j7, j5
  jstb j13, j7, 0
  jldi j8, 8
  jadd j1, j1, j8
  jldi j8, 1
  jsub j3, j3, j8
  jjmp sx_n
sx_nd:
  jst j4, j13, ACTN
  jld j1, j13, AACT             ; (the two lists change places)
  jst j2, j13, AACT
  jst j1, j13, ANEXT
  jld j6, j13, TCUR             ; the next step, and its greeting
  jldi j7, 1
  jadd j6, j6, j7
  jst j6, j13, TCUR
  jcall press
  jjmp s_step

s_done:
  jldi j15, 1                   ; (who listens goes on listening: j15 is its while)
  jldi j13, 0                   ; unless it is quiet
  jld j13, j13, WHISP
  jjnz j13, l_skip
  jldi j13, 0                   ; nor if this song is only heard
  jld j13, j13, SQ
  jjnz j13, l_skip
  jldi j13, 0                   ; the shape learns: every piece that woke in this song (AWOKL), no other
  jst j13, j13, LCNT
ln_top:
  jldi j13, 0
  jld j2, j13, LCNT
  jld j1, j13, WOKN
  jsub j1, j2, j1
  jjz j1, l_skip
  jld j1, j13, AWOKL
  jldi j3, 3
  jshl j3, j2, j3
  jadd j1, j1, j3
  jld j1, j1, 0                 ; the piece
  jldi j3, 1
  jadd j2, j2, j3
  jst j2, j13, LCNT
    jldi j13, 3
    jshl j3, j1, j13
    jldi j13, 0
    jld j4, j13, AFT
    jadd j4, j4, j3
    jld j5, j4, 0               ; when it woke
    jldi j13, 63
    jsar j14, j5, j13
    jjnz j14, ln_next           ; it did not wake
    jldi j13, 0
    jld j3, j13, AW
    jldi j4, 3
    jshl j4, j1, j4
    jadd j3, j3, j4             ; its weights
    jldi j4, 48
    jmul j4, j1, j4
    jld j6, j13, ANB
    jadd j4, j4, j6             ; its neighbors
    jld j6, j13, ARATE
    jadd j6, j6, j1             ; its rate
    jldi j10, 6
    jwhile j10
      jld j8, j4, 0
      jldi j14, 63
      jsar j14, j8, j14
      jjnz j14, l_next          ; past the edge
      jldi j13, 0
      jld j14, j13, ASHELL
      jadd j14, j14, j8
      jldb j14, j14, 0
      jld j12, j13, LIM
      jsub j14, j14, j12
      jldi j12, 63
      jsar j14, j14, j12
      jjz j14, l_next           ; in a doll that is not open yet
      jldi j14, 3
      jshl j8, j8, j14
      jldi j13, 0
      jld j14, j13, AFT
      jadd j8, j8, j14
      jld j12, j8, 0
      jldi j14, 63
      jsar j14, j12, j14
      jjnz j14, l_weaken        ; it did not wake
      jsub j14, j12, j5         ; together: (ft[q] - ft[i])^2 <= 1
      jmul j14, j14, j14
      jldi j13, 2
      jsub j14, j14, j13
      jldi j13, 63
      jsar j14, j14, j13
      jjz j14, l_next
      jldb j13, j3, 0           ; it speaks more: + its rate, up to 255
      jldb j14, j6, 0
      jadd j13, j13, j14
      jldi j14, 255
      jsub j14, j14, j13
      jldi j12, 63
      jsar j14, j14, j12
      jjz j14, l_store
      jldi j13, 255
    l_store:
      jstb j13, j3, 0
      jjmp l_next
    l_weaken:                   ; it speaks one less, down to 0
      jldb j13, j3, 0
      jjz j13, l_next
      jldi j14, 1
      jsub j13, j13, j14
      jstb j13, j3, 0
    l_next:
      jldi j13, 1
      jadd j3, j3, j13
      jsub j10, j10, j13
      jldi j13, 8
      jadd j4, j4, j13
    jwend
    jldb j13, j6, 0             ; its rate drops by one, down to 1
    jldi j14, 1
    jsub j14, j13, j14
    jjz j14, l_cons
    jldi j14, 1
    jsub j13, j13, j14
    jstb j13, j6, 0
  l_cons:
    jldi j13, 0                 ; and it keeps its total, if born so
    jld j13, j13, CONS
    jjz j13, ln_next
    jcall conserve
  ln_next:
  jjmp ln_top
l_skip:
  jret

; The answer to a song: how many steps it lasted (TCUR), then the top face of every step as a stream of bits, 64 per
; word. Uses j1-j14.
answer:
  jldi j13, 0
  jld j1, j13, TCUR
  jst j1, j13, WORD
  jcall0 j13, say
  jld j3, j13, TCUR
  jld j4, j13, N2
  jmul j3, j3, j4               ; how many bits
  jldi j4, 63
  jadd j3, j3, j4
  jldi j4, 6
  jshr j3, j3, j4               ; the words they are in
  jst j3, j13, PTOPW
  jld j2, j13, ATOP
an_l:
  jjz j3, a_done
  jld j5, j2, 0
  jldi j13, 0
  jst j5, j13, WORD
  jcall0 j13, say
  jldi j4, 8
  jadd j2, j2, j4
  jldi j4, 1
  jsub j3, j3, j4
  jjmp an_l
a_done:
  jret

; Its own fingerprint: every weight and rate into j0 = (j0 * 31 + v) mod 2^48. Uses j0-j5, j12-j14.
fingerprint:
  jldi j0, 0
  jldi j13, 0
  jld j1, j13, AW
  jld j2, j13, ARATE
  jld j3, j13, PP
  jwhile j3
    jldi j5, 6
    jwhile j5
      jldb j12, j1, 0
      jcall mix
      jldi j4, 1
      jadd j1, j1, j4
      jsub j5, j5, j4
    jwend
    jldi j4, 2
    jadd j1, j1, j4
    jldb j12, j2, 0
    jcall mix
    jldi j4, 1
    jadd j2, j2, j4
    jsub j3, j3, j4
  jwend
  jret

; One request through the window: kind j10, a = j11, b = j12 -> j13 = its answer. Uses j14.
ask:
  jldi j14, 1
  jldi j13, 0
  jst j14, j13, QUEUE
  jst j10, j13, QUEUE + 8
  jst j11, j13, QUEUE + 16
  jst j12, j13, QUEUE + 24
  jldi j14, QUEUE
  jsys j14, j14
  jldi j13, 0
  jld j13, j13, QUEUE + 32
  jret

; The next letter from its mailbox (request 31) into MAIL; while it is empty it sleeps until the doorbell (29), and
; looks again. If nobody is left who could greet it, it ends. Uses j1, j10-j14.
jwhile j1
  jldi j10, 29
  jcall ask
  jldi j1, 1                    ; nobody is left who could greet it (-1): waiting again would spin for nothing
  jadd j1, j13, j1
  jjz j1, h_alone
jwcheck
hear:
  jldi j10, 31
  jldi j11, MAIL
  jldi j12, 16
  jcall ask
  jldi j1, 1
  jsub j1, j13, j1
jwend
h_got:
  jret
h_alone:
  jhalt

; Says WORD to its mother (P0, request 30). Uses j10-j14.
say:
  jldi j13, 0
  jld j12, j13, WORD
  jldi j10, 30
  jldi j11, 0
  jcall ask
  jret

; j0 = (j0 * 31 + j12) mod 2^48. Uses j13, j14.
mix:
  jldi j13, 31
  jmul j0, j0, j13
  jadd j0, j0, j12
  jldi j13, 0
  jld j14, j13, M48
  jand j0, j0, j14
  jret
