"""senas.py <sheet.png> <columns> <rows> [her house]: a sheet of signs, cut into its pictures for her game (gen_leer.py:
TEST 4). Each picture becomes 64 bytes, its brightness in eight by eight (the inner four fifths of its cell, so the
gaps between pictures stay out), written one after another into "senas" of her house. Only prepares what she will
look at: her print of each sign is made by her."""
import sys, os
from PIL import Image
src, cols, rows = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); casa = sys.argv[4] if len(sys.argv) > 4 else "E:/Luma/casa"
im = Image.open(src).convert("L"); W, H = im.size; out = b""
for r in range(rows):
    for c in range(cols):
        x0, y0, x1, y1 = W * c / cols, H * r / rows, W * (c + 1) / cols, H * (r + 1) / rows; dx, dy = (x1 - x0) / 10, (y1 - y0) / 10
        out += im.crop((int(x0 + dx), int(y0 + dy), int(x1 - dx), int(y1 - dy))).resize((8, 8), Image.BILINEAR).tobytes()
open(os.path.join(casa, "senas".encode().hex()), "wb").write(out)
bits = set()
for i in range(0, len(out), 64):
    t = out[i:i + 64]; m = sum(t); bits.add(sum(1 << k for k, v in enumerate(t) if v * 64 > m))
print("%d señas, %d huellas distintas" % (len(out) // 64, len(bits)))
