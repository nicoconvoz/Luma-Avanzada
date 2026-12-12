"""senas_huellas.py [huellas.txt] [her house]: the signs of her game (gen_leer.py: TEST 4) from their prints, without the
sheet. Each print (64 bits, one per line in hexadecimal) becomes 64 bytes of brightness for her house file "senas": 255
where it is light, 0 where it is shadow. Her rule (a light where the brightness is above its own mean) gives back the
same print, bit for bit: a light is 255 * 64 above the sum (at most 255 * 63), a shadow is 0 and never above it."""
import sys, os
aqui = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(aqui, "..", "..", "documentacion", "razar", "datos", "huellas-de-las-senas.txt")
casa = sys.argv[2] if len(sys.argv) > 2 else "E:/Luma/casa"
P = [int(l.strip(), 16) for l in open(src, encoding="utf-8") if l.strip() and not l.startswith("#")]
out = b"".join(bytes(255 if (p >> k) & 1 else 0 for k in range(64)) for p in P)
for p in P:
    if p == 0 or p == (1 << 64) - 1: sys.exit("a print all light or all shadow has no mean to stand on: %016X" % p)
open(os.path.join(casa, "senas".encode().hex()), "wb").write(out)
print("%d señas, %d huellas distintas" % (len(P), len(set(P))))
