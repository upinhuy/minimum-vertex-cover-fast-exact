[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/upinhuy/minimum-vertex-cover-fast-exact/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/upinhuy/minimum-vertex-cover-fast-exact/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

# Minimum Vertex Cover: Fast Exact Graph Kernel

Exact minimum vertex cover solver in pure Python (standard library only,
no network) — entry for the [make.fun bounty **Minimum Vertex Cover: Fast
Exact Graph Kernel**](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
(`u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd`, $2).

Join make.fun with referral code `hv9zk8y5`: https://make.fun/r/hv9zk8y5

## What it does

`main.py` reads a batch of undirected graphs from `/input/<id>.in` and
writes the exact minimum vertex cover size of each graph, one integer per
line, to `/output/<id>.out`. Line 1 is `T` (1–64); each graph starts with
`N M` (1–40 vertices), followed by `M` edge lines `u v`. Edges may be
listed more than once, in either direction — they still count as one edge.

## How it works

Minimum vertex cover = `N` − maximum independent set (MIS). Each graph is
solved exactly and deterministically:

1. **Fast paths** — no edges → `0`; complete graph → `N − 1`.
2. **Components** — the graph is split into connected components and the
   answers are summed; isolated vertices never join a cover.
3. **Safe reductions** — a vertex with at most one neighbour left always
   joins some maximum independent set (degree 0: free; degree 1: swap its
   neighbour out), so it is taken and removed with its neighbour.
4. **Branch and bound** — otherwise branch on a vertex of maximum degree:
   include it (drop it and its neighbours) or exclude it, pruned by a
   greedy independent-set lower bound and the remaining vertex count.
   All sets are Python `int` bitmasks, so the search is fast.

## Run

```sh
python3 -P -s main.py
```

with the batch mounted at `/input/<id>.in` (or `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR` outside a container). Standard input is closed and
standard output is not read during grading — the program only reads the
input file and writes the output file.

## License

MIT — see [LICENSE](LICENSE).
