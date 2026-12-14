# Minimum Vertex Cover — Exact Fast Solver

## Input / Output Specification

**Input** (`/input/*.in`):
- Line 1: integer `T` (1 ≤ T ≤ 64), number of test cases
- For each test case:
  - Line 1: `N M` (1 ≤ N ≤ 40, vertices 0..N-1)
  - Next `M` lines: `u v` (undirected edge, u ≠ v)

**Output** (`/output/<id>.out`):
- `T` lines, each containing the exact minimum vertex cover size for the corresponding graph

## Method

Represents each graph as an array of 64-bit adjacency bitmasks. Uses a bounded branch-and-bound search with memoization on the alive-vertex mask. At each step, picks a maximum-degree vertex `v` and branches: (1) include `v` in the cover, or (2) exclude `v` and force all its neighbours into the cover. Prunes using a greedy maximal matching lower bound on the remaining alive vertices. Strips isolated vertices immediately (degree-0 vertices contribute 0 to the cover). Deterministic, no randomness, standard library only, runs under `python3 -P -s`.

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/ker692975/makefun-vertex-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/ker692975/makefun-vertex-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)