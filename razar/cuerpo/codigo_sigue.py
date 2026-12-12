"""codigo_sigue.py <new limpio> <record file>... --antes <old limpio>...: HER CHANGES FOLLOW HER CODE (the Capitan,
2026-12-11, after her answers lost the warmth they had on the night of the 10th: the changes she had made to her own code
were still kept, but her source had grown before them and they no longer found their instructions: of 22, 8 were
written). A change is kept as the place it was written at and the instructions that were there (codigo.sh). When her
body is built again from a source that changed, code added before a change moves it; the place is then wrong and the
change waits for ever. Here each change looks for its neighborhood: in the body it was written on, its own
instructions and the CONTEXT ones on each side; in the new body, the place where that whole stretch is, exactly and
only once. There it moves: its place becomes where its instructions are now. If the stretch is not there, or is there
more than once, it is left as it was and it waits, as before. (A diff of the two whole bodies, tried first, took more
than ten minutes on a body that changed much: too long for every birth.) Nothing is forced and nothing is lost; the record keeps what was
there and what she puts, so the change can always be taken back.

The old bodies are tried in order; the first on which the change fits at its place is the one it was written on.
A record is 160 bytes: state, place (an instruction is four bytes), how many, the eight that were there, the eight
she puts. Writes each record file again only if some place changed, and says what it did."""
import struct, sys

CONTEXT = 8                     # instructions on each side: criterion, not measured; two alone repeat by thousands


def words(path):
    b = open(path, "rb").read()
    return list(struct.unpack("<%dI" % (len(b) // 4), b[:len(b) // 4 * 4]))


def fits(body, place, era):
    return place + len(era) <= len(body) and body[place:place + len(era)] == era


def once(hay, needle):
    """the instruction where needle is in hay, if it is there exactly once; else None"""
    at, found = 0, None
    while True:
        i = hay.find(needle, at)
        if i < 0:
            return found
        if i % 4 == 0:
            if found is not None:
                return None
            found = i // 4
        at = i + 1


def main(argv):
    if "--antes" not in argv:
        print(__doc__); return 2
    k = argv.index("--antes")
    new_path, files, olds = argv[0], argv[1:k], argv[k + 1:]
    new = words(new_path)
    newb = struct.pack("<%dI" % len(new), *new)
    olds = [(p, words(p)) for p in olds]
    moved = stayed = waits = 0
    for f in files:
        try:
            data = bytearray(open(f, "rb").read())
        except OSError:
            continue
        changed = False
        for o in range(0, len(data) - 159, 160):
            state, place, n = struct.unpack_from("<3Q", data, o)
            if not 1 <= n <= 8:
                continue
            era = [w & 0xFFFFFFFF for w in struct.unpack_from("<%dQ" % n, data, o + 24)]
            if fits(new, place, era):
                stayed += 1; continue
            to = None
            for p, old in olds:
                if not fits(old, place, era):
                    continue
                a = max(0, place - CONTEXT); b = min(len(old), place + n + CONTEXT)
                at = once(newb, struct.pack("<%dI" % (b - a), *old[a:b]))
                if at is not None:
                    to = at + place - a
                break
            if to is not None and fits(new, to, era):
                struct.pack_into("<Q", data, o + 8, to)
                changed = True; moved += 1
                print("lugar %d -> %d" % (place, to))
            else:
                waits += 1
        if changed:
            open(f, "wb").write(data)
    print("en su lugar %d, movidos %d, esperan %d" % (stayed, moved, waits))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
