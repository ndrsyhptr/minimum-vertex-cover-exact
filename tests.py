"""Tests for the exact minimum vertex cover solver in main.py.

Run: python3 -m unittest tests -v
"""
import itertools
import random
import unittest

from main import solve_graph


def brute_force(n, edges):
    edges = [(u, v) for u, v in edges if u != v]
    for k in range(n + 1):
        for comb in itertools.combinations(range(n), k):
            cover = set(comb)
            if all(u in cover or v in cover for u, v in edges):
                return k
    return 0


def cube(d):
    n = 1 << d
    edges = []
    for u in range(n):
        for b in range(d):
            v = u ^ (1 << b)
            if u < v:
                edges.append((u, v))
    return n, edges


class TestSolver(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(solve_graph(0, []), 0)
        self.assertEqual(solve_graph(5, []), 0)

    def test_single_edge(self):
        self.assertEqual(solve_graph(2, [(0, 1)]), 1)

    def test_path_and_cycle(self):
        for n in range(2, 11):
            path = [(i, i + 1) for i in range(n - 1)]
            self.assertEqual(solve_graph(n, path), n // 2)
        for n in range(3, 11):
            cycle = [(i, (i + 1) % n) for i in range(n)]
            self.assertEqual(solve_graph(n, cycle), (n + 1) // 2)

    def test_hypercube(self):
        for d in range(1, 6):
            n, edges = cube(d)
            self.assertEqual(solve_graph(n, edges), n // 2)

    def test_complete_bipartite(self):
        n, m = 20, 20
        edges = [(u, n + v) for u in range(n) for v in range(m)]
        self.assertEqual(solve_graph(n + m, edges), min(n, m))

    def test_kneser_and_multipartite(self):
        # Kneser K(8,2): 28 vertices, minimum cover 21 (not the matching 16),
        # a regression for the clique-cover bound used while branching.
        pairs = list(itertools.combinations(range(8), 2))
        edges = [(i, j) for i in range(len(pairs)) for j in range(i + 1, len(pairs))
                 if not set(pairs[i]) & set(pairs[j])]
        self.assertEqual(solve_graph(len(pairs), edges), 21)
        # complete multipartite 13 parts of 3 and two of 20: cover = n - largest part
        parts = [3] * 13 + [20, 20]
        groups, start = [], 0
        for size in parts:
            groups.append(list(range(start, start + size)))
            start += size
        edges = [(u, v) for a in range(len(groups)) for b in range(a + 1, len(groups))
                 for u in groups[a] for v in groups[b]]
        self.assertEqual(solve_graph(start, edges), start - 20)

    def test_random_against_brute_force(self):
        rng = random.Random(7)
        for _ in range(200):
            n = rng.randint(1, 10)
            edges = []
            for _ in range(rng.randint(0, 3 * n)):
                u, v = rng.randrange(n), rng.randrange(n)
                if u != v:
                    edges.append((u, v))
            self.assertEqual(solve_graph(n, edges), brute_force(n, edges), (n, edges))


if __name__ == "__main__":
    unittest.main()
