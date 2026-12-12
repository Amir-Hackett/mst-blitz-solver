import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as f:
        tok = f.read().split()
    n = int(tok[0])
    m = int(tok[1])
    us = list(map(int, tok[2:2 + 3 * m:3]))
    vs = list(map(int, tok[3:3 + 3 * m:3]))
    ws = list(map(int, tok[4:4 + 3 * m:3]))
    order = sorted(range(m), key=ws.__getitem__)
    parent = list(range(n))
    total = 0
    need = n - 1
    for i in order:
        if need == 0:
            break
        a = us[i]
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        b = vs[i]
        while parent[b] != b:
            parent[b] = parent[parent[b]]
            b = parent[b]
        if a != b:
            parent[a] = b
            total += ws[i]
            need -= 1
    ans = total if need == 0 else -1
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("%d\n" % ans)


main()
