"""Minimum vertex cover: exact, fast, pure-stdlib Python.

Reads a batch of undirected graphs from /input/<id>.in and writes the
exact minimum vertex cover size of each graph, one integer per line,
to /output/<id>.out.

Method: min vertex cover = N - max independent set (MIS).  Each graph is
split into connected components; per component the MIS is found by a
bitmask branch-and-bound search with safe reductions (a vertex with at
most one neighbour left always joins some maximum independent set) and
branching on a vertex of maximum degree.  Deterministic, no network,
standard library only.
"""

import os
import sys


def _dirs():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return in_dir, out_dir


def _find_input(in_dir):
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            return os.path.join(in_dir, name)
    raise FileNotFoundError("no .in file in " + in_dir)


def _components(adj, n):
    """Yield vertex bitmasks of the connected components with >= 1 edge."""
    seen = 0
    all_v = (1 << n) - 1
    # Vertices with no edges are isolated: they never join a cover and
    # always join the independent set; count them separately.
    iso = 0
    for v in range(n):
        if adj[v] == 0:
            iso += 1
            seen |= 1 << v
    rest = all_v ^ seen
    comps = []
    while rest:
        seed = rest & -rest
        comp = 0
        frontier = seed
        while frontier:
            comp |= frontier
            nxt = 0
            f = frontier
            while f:
                b = f & -f
                nxt |= adj[b.bit_length() - 1]
                f ^= b
            frontier = nxt & rest & ~comp
        comps.append(comp)
        rest ^= comp
    return iso, comps


def _greedy_is(adj, p):
    """Size of a greedy independent set inside bitmask p (lower bound)."""
    cnt = 0
    while p:
        # Pick a vertex of minimum degree inside p.
        best_v = -1
        best_d = 1 << 30
        q = p
        while q:
            b = q & -q
            v = b.bit_length() - 1
            d = (adj[v] & p).bit_count()
            if d < best_d:
                best_d = d
                best_v = v
                if d == 0:
                    break
            q ^= b
        cnt += 1
        p &= ~(1 << best_v | adj[best_v])
    return cnt


def solve_graph(n, adj):
    """Exact minimum vertex cover size of one graph (adj = bitmasks)."""
    # Fast paths.
    edges = 0
    for v in range(n):
        edges += adj[v].bit_count()
    edges //= 2
    if edges == 0:
        return 0
    if edges == n * (n - 1) // 2:
        return n - 1
    iso, comps = _components(adj, n)
    mis = iso
    for comp in comps:
        mis += _mis_core(adj, comp)
    return n - mis


def _mis_core(adj, p):
    """Maximum independent set size inside vertex bitmask p.

    Bitmask branch and bound: a vertex with at most one neighbour left
    always joins some maximum independent set (degree 0: free; degree 1:
    swap its neighbour out), otherwise branch on a vertex of maximum
    degree -- include it (drop it and its neighbours) or exclude it.
    """
    best = _greedy_is(adj, p)
    stack = [(p, 0)]
    while stack:
        p, cur = stack.pop()
        mv = -1
        while p:
            md = -1
            take = -1
            q = p
            while q:
                b = q & -q
                v = b.bit_length() - 1
                d = (adj[v] & p).bit_count()
                if d <= 1:
                    take = v
                    break
                if d > md:
                    md = d
                    mv = v
                q ^= b
            if take < 0:
                break
            cur += 1
            p &= ~((1 << take) | adj[take])
        if p == 0:
            if cur > best:
                best = cur
            continue
        if cur + p.bit_count() <= best:
            continue
        # Branch on the maximum-degree vertex: include it first.
        stack.append((p & ~(1 << mv), cur))
        stack.append((p & ~((1 << mv) | adj[mv]), cur + 1))
    return best


def main():
    in_dir, out_dir = _dirs()
    in_path = _find_input(in_dir)
    with open(in_path, "rb") as f:
        data = f.read().split()
    nums = list(map(int, data))
    t = nums[0]
    idx = 1
    out_lines = []
    for _ in range(t):
        n = nums[idx]
        m = nums[idx + 1]
        idx += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[idx]
            v = nums[idx + 1]
            idx += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out_lines.append(str(solve_graph(n, adj)))
    stem = os.path.basename(in_path)[:-3]
    out_path = os.path.join(out_dir, stem + ".out")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w") as f:
        f.write("\n".join(out_lines) + "\n")


if __name__ == "__main__":
    main()


