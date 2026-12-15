# Minimum Vertex Cover - Exact Branch and Bound

## Input / Output Specification

**Input** (single file matching `/input/*.in`):
- Line 1: `T` (1 ≤ T ≤ 64) — number of test cases
- For each test case:
  - Line: `N M` (1 ≤ N ≤ 40, 0 ≤ M ≤ N(N-1)/2)
  - `M` lines: `u v` (1-indexed, undirected edges, duplicates allowed)

**Output** (written to `/output/<stem>.out` where `<stem>` is the input filename without extension):
- `T` lines, each containing the exact minimum vertex cover size for the corresponding graph

## Method

Exact branch-and-bound with bitmask representation (N ≤ 40 fits in a 64-bit integer).  
Adjacency is stored as a list of 64-bit bitmasks for O(1) neighborhood queries.

1. **Greedy upper bound**: repeatedly pick a maximum-degree vertex into the cover until no edges remain; this count initializes `best`. Implemented with an incremental degree array to avoid copying adjacency lists.
2. **Recursive search** over an alive-vertex mask with accumulated cost:
   - Prune immediately when `cost ≥ best`.
   - Strip isolated vertices from the mask at each node (canonicalizes memo keys).
   - Memoize visited masks with the lowest cost seen; prune if the same mask was reached at `cost ≤ current cost`.
   - In one pass over alive vertices compute both:
     - a greedy maximal matching size (lower bound: prune when `cost + matching ≥ best`)
     - the maximum-degree vertex to branch on.
   - **Branch 1**: take the max-degree vertex (`cost + 1`).
   - **Branch 2**: exclude it and take all its neighbours (`cost + degree`).
   - Explore Branch 1 first (usually tighter).
   - When the mask empties, update `best`.
3. Bit iteration uses `lsb = m & -m`; population count uses `int.bit_count()`.

All parsing uses `map(int, data.split())` on the full input buffer. Standard library only, Python 3.13.

### Optimizations

- **Incremental greedy bound**: maintains a degree array updated in O(degree) per picked vertex, avoiding O(N²) adjacency copies.
- **Canonical masks**: isolated vertices stripped before memo lookup, reducing state space.
- **Single-pass matching + branching**: greedy maximal matching and max-degree selection share one loop over alive vertices.
- **Bit-parallel operations**: all neighborhood queries and mask updates use 64-bit integer arithmetic.

## Badges

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/ker692975/makefun-vertex-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/ker692975/makefun-vertex-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)