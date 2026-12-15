import os
import sys

def solve_graph(n, edge_pairs):
    if n == 0 or not edge_pairs:
        return 0
    adj = [0] * n
    for u, v in edge_pairs:
        if u != v:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
    if not any(adj):
        return 0
    sys.setrecursionlimit(max(1000, 4 * n + 100))
    active = (1 << n) - 1
    best = 0
    undo = []

    def upper_bound(active, need):
        # clique cover bound: greedy coloring of the complement
        colors = []
        t = active
        while t:
            b = t & -t
            i = b.bit_length() - 1
            t ^= b
            ai = ~adj[i]
            for ci in range(len(colors)):
                if not (ai & colors[ci]):
                    colors[ci] |= b
                    break
            else:
                colors.append(b)
                if len(colors) > need:
                    return len(colors)
        ub = len(colors)
        if ub <= need:
            return ub
        # matching bound: alpha <= |V| - matching
        m = 0
        r = active
        while r:
            b = r & -r
            i = b.bit_length() - 1
            nb = adj[i] & r & ~b
            if nb:
                j = (nb & -nb).bit_length() - 1
                m += 1
                r &= ~b & ~(1 << j)
            else:
                r &= ~b
        ub2 = active.bit_count() - m
        return ub if ub < ub2 else ub2

    def rec(active, cur):
        nonlocal best
        start = len(undo)
        vmax = -1
        while active:
            # pick min-degree vertex, track max-degree one
            mind = 64
            mv = -1
            maxd = -1
            vmax = -1
            t = active
            while t:
                b = t & -t
                i = b.bit_length() - 1
                t ^= b
                d = (adj[i] & active).bit_count()
                if d > maxd:
                    maxd = d
                    vmax = i
                if d < mind:
                    mind = d
                    mv = i
                    if d <= 1:
                        break
            if mind == 0:
                cur += 1
                active &= ~(1 << mv)
                continue
            if mind == 1:
                u = (adj[mv] & active).bit_length() - 1
                cur += 1
                active &= ~((1 << mv) | (1 << u))
                continue
            if mind == 2:
                nb = adj[mv] & active
                u = nb.bit_length() - 1
                w = (nb & ~(1 << u)).bit_length() - 1
                if adj[u] & (1 << w):
                    cur += 1
                    active &= ~((1 << mv) | (1 << u) | (1 << w))
                else:
                    # fold: merge w into u, remove v
                    old_u = adj[u]
                    adj[u] |= adj[w]
                    x = adj[w] & active
                    while x:
                        b = x & -x
                        xi = b.bit_length() - 1
                        x ^= b
                        if xi != u:
                            undo.append((xi, adj[xi]))
                            adj[xi] |= (1 << u)
                    undo.append((u, old_u))
                    cur += 1
                    active &= ~((1 << mv) | (1 << w))
                continue
            break
        if not active:
            if cur > best:
                best = cur
            for idx, val in reversed(undo[start:]):
                adj[idx] = val
            del undo[start:]
            return
        if cur + upper_bound(active, best - cur) > best:
            # branch on max-degree vertex (from the last full scan)
            v = vmax
            # include v
            rec(active & ~(1 << v) & ~adj[v], cur + 1)
            # exclude v
            rec(active & ~(1 << v), cur)
        for idx, val in reversed(undo[start:]):
            adj[idx] = val
        del undo[start:]

    rec(active, 0)
    return n - best

def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(indir):
        os.makedirs(outdir, exist_ok=True)
        for name in sorted(os.listdir(indir)):
            if not name.endswith(".in"):
                continue
            with open(os.path.join(indir, name), "rb") as f:
                data = f.read()
            case = name[:-3]
            with open(os.path.join(outdir, case + ".out"), "w") as f:
                f.write(solve_text(data))
        return
    # Local convenience only: when no /input directory exists, answer a batch
    # piped on stdin, and never block waiting for one that may not come.
    try:
        import select
        ready = select.select([sys.stdin], [], [], 0.2)[0]
    except (ImportError, ValueError, OSError):
        ready = []
    if ready:
        sys.stdout.write(solve_text(sys.stdin.buffer.read()))


def solve_text(data):
    parts = data.split()
    if not parts:
        return ""
    it = iter(parts)
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it)); m = int(next(it))
        edges = []
        for _ in range(m):
            edges.append((int(next(it)), int(next(it))))
        out.append(str(solve_graph(n, edges)))
    return "\n".join(out) + "\n"

if __name__ == "__main__":
    main()
