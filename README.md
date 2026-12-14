# Minimum Vertex Cover: Fast Exact Graph Kernel

![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)
![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/brianwang1226/vertex-cover-kernel/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/brianwang1226/vertex-cover-kernel/reward.svg)

Entry for the make.fun competition
[Minimum Vertex Cover: Fast Exact Graph Kernel](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd).

Exact minimum vertex cover sizes for batches of up to 64 undirected graphs
of up to 40 vertices, in pure Python. The solver works on the complement
problem, a maximum independent set, over vertex bitmasks: a greedy
smallest-degree independent set gives the lower bound, degree-at-most-one
vertices are reduced away, a greedy clique cover bounds what is left, and
the search branches on a vertex of maximum degree.

Run: `python3 -P -s main.py` (reads the batch from `/input/<id>.in`, or
`$MAKEFUN_INPUT_DIR`, and writes answers to `/output/<id>.out`, or
`$MAKEFUN_OUTPUT_DIR`).
