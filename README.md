# Minimum Vertex Cover: exact solver (bitmask branch and reduce)

Exact minimum vertex cover for small graphs (up to 40 vertices), written in
pure Python 3.13 with no dependencies.

The solver computes a maximum independent set by branch and reduce and returns
`n - alpha` as the minimum vertex cover:

- bitmask adjacency, so each neighbourhood is one integer;
- reductions: isolated vertex (take it), degree 1 (take its neighbour),
  degree 2 (take the vertex when its neighbours are adjacent, otherwise fold
  the two neighbours together), with an undo log so branches stay cheap;
- upper bound: greedy clique cover (colouring of the complement), stopped
  early once it can no longer prune, plus a greedy maximal-matching bound;
- branching on the maximum-degree vertex: include it, or exclude it.

Input: `t` test cases, each `n m` followed by `m` edges `u v` (0-indexed).
Output: one line per test case with the minimum vertex cover size.

Run: `python3 main.py < input.in > output.out`

Correctness is checked against exhaustive search on random small graphs and
against a maximum-matching (Konig) solver on bipartite graphs.
