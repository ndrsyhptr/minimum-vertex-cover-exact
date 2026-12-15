# minimum-vertex-cover-exact

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/ndrsyhptr/minimum-vertex-cover-exact/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/ndrsyhptr/minimum-vertex-cover-exact/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover for small graphs (up to 40 vertices), written in
pure Python 3.13 with no dependencies. Every graph is answered exactly,
including non-bipartite ones where a plain maximum-matching kernel would be
wrong.

The solver computes a maximum independent set by branch and reduce and returns
`n - alpha` as the minimum vertex cover:

- bitmask adjacency, so each neighbourhood is one integer;
- reductions: isolated vertex (take it), degree 1 (take its neighbour),
  degree 2 (take the vertex when its neighbours are adjacent, otherwise fold
  the two neighbours together), with an undo log so branches stay cheap;
- upper bound: greedy clique cover (colouring of the complement), stopped
  early once it can no longer prune, plus a greedy maximal-matching bound;
- branching on the maximum-degree vertex: include it, or exclude it.

## Run it

```sh
python3 main.py < input.in > output.out
```

Input: `t` test cases, each `n m` followed by `m` edges `u v` (0-indexed).
Output: one line per test case with the minimum vertex cover size.

Correctness is checked against exhaustive search on random small graphs, on
hypercubes, paths, cycles, complete bipartite graphs, Kneser graphs and
complete multipartite graphs: `python3 -m unittest tests -v`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=wj6hdkn3&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>
