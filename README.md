# Minimum Vertex Cover: Fast Exact Graph Kernel — make.fun entry

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/tachyon0215/muse-vertex1214-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/tachyon0215/muse-vertex1214-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover solver in Python (standard library only). The answer for each graph is N minus the size of a maximum independent set. Per connected component, vertices of degree at most one are peeled into the independent set (an exact reduction that collapses trees and sparse fringes), and the remaining core is solved as a maximum clique of the complement graph with Tomita-style greedy-colouring branch-and-bound. Duplicate edge lines are ignored by the bitmask adjacency.

Verified on the kit's public examples (brief, edge cases, and the random-regular practice test) with byte-identical deterministic output across repeated runs, and cross-checked against brute force on random small graphs.

Run: `python3 main.py` (reads the only file in /input, writes /output/<id>.out; directories can be overridden with $MAKEFUN_INPUT_DIR / $MAKEFUN_OUTPUT_DIR).

Entry for the [Minimum Vertex Cover: Fast Exact Graph Kernel](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) bounty on make.fun.
