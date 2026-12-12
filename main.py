import gc
import os
from itertools import compress

gc.disable()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as f:
        tok = f.read().split()
    n = int(tok[0])
    m = int(tok[1])
    ans = -1
    if n == 1:
        ans = 0
    elif m >= n - 1:
        ws = list(map(int, tok[4::3]))
        us = list(map(int, tok[2::3]))
        vs = list(map(int, tok[3::3]))
        wg = ws.__getitem__
        ug = us.__getitem__
        vg = vs.__getitem__
        # comp[v]: label of v's component (quick-find); mem[label]: its vertices,
        # None while the component is a single vertex.
        comp = list(range(n))
        cg = comp.__getitem__
        mem = [None] * n
        total = 0
        need = n - 1
        rest = range(m)
        while rest:
            # Filter-Kruskal: sort only the lightest part when edges far outnumber
            # the joins still needed; drop heavier edges inside one component unsorted.
            r = len(rest)
            lim = 2 * need + 2048
            if 2 * lim >= r:
                light = sorted(rest, key=wg)
                rest = None
            else:
                samp = sorted(map(wg, rest[::r // 256]))
                p = samp[lim * len(samp) // r]
                rw = list(map(wg, rest))
                light = sorted(compress(rest, map(p.__ge__, rw)), key=wg)
                rest = list(compress(rest, map(p.__lt__, rw)))
            for a, b, i in zip(map(ug, light), map(vg, light), light):
                ca = comp[a]
                cb = comp[b]
                if ca != cb:
                    ma = mem[ca]
                    mb = mem[cb]
                    if mb is None:
                        if ma is None:
                            mem[ca] = [ca, cb]
                        else:
                            ma.append(cb)
                        comp[cb] = ca
                    elif ma is None:
                        mb.append(ca)
                        comp[ca] = cb
                    else:
                        if len(ma) < len(mb):
                            ca, ma, mb = cb, mb, ma
                        if len(mb) > 32:
                            any(map(comp.__setitem__, mb, [ca] * len(mb)))
                        else:
                            for x in mb:
                                comp[x] = ca
                        ma += mb
                    total += ws[i]
                    need -= 1
                    if not need:
                        break
            if not need:
                ans = total
                break
            if rest:
                rest = list(compress(rest, map(int.__ne__, map(cg, map(ug, rest)), map(cg, map(vg, rest)))))
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("%d\n" % ans)
    os._exit(0)


main()
