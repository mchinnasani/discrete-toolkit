"""Tests for discrete-toolkit. Run with: python -m pytest or python tests/test_toolkit.py"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from discrete_toolkit import combinatorics as comb
from discrete_toolkit import graphs, logic
from discrete_toolkit import number_theory as nt


# ---------------------------------------------------------------- number theory
def test_gcd_matches_math():
    for a, b in [(48, 36), (17, 5), (0, 9), (270, 192)]:
        assert nt.gcd(a, b) == math.gcd(a, b)


def test_extended_gcd_bezout():
    for a, b in [(240, 46), (17, 5), (35, 64)]:
        g, x, y = nt.extended_gcd(a, b)
        assert a * x + b * y == g == math.gcd(a, b)


def test_mod_inverse():
    inv = nt.mod_inverse(3, 11)
    assert (3 * inv) % 11 == 1


def test_mod_pow():
    assert nt.mod_pow(2, 100, 1_000_000_007) == pow(2, 100, 1_000_000_007)


def test_is_prime():
    primes = [2, 3, 5, 1_000_000_007, 2_147_483_647]
    composites = [1, 4, 561, 1_000_000_006, 25326001]  # 561 = Carmichael
    assert all(nt.is_prime(p) for p in primes)
    assert not any(nt.is_prime(c) for c in composites)


def test_factorization_and_phi():
    assert nt.prime_factorization(5040) == {2: 4, 3: 2, 5: 1, 7: 1}
    assert nt.euler_phi(10) == 4
    assert nt.euler_phi(97) == 96  # prime


def test_crt():
    # x = 2 (mod 3), x = 3 (mod 5), x = 2 (mod 7)  ->  x = 23 (mod 105)
    assert nt.crt([2, 3, 2], [3, 5, 7]) == 23


# ---------------------------------------------------------------- graphs
G = {"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}


def test_bfs_distances():
    assert graphs.bfs(G, "a") == {"a": 0, "b": 1, "c": 1, "d": 2}


def test_dfs_preorder():
    assert graphs.dfs(G, "a") == ["a", "b", "d", "c"]


def test_topological_sort():
    order = graphs.topological_sort(G)
    assert order.index("a") < order.index("b") < order.index("d")


def test_topological_sort_detects_cycle():
    try:
        graphs.topological_sort({"a": ["b"], "b": ["a"]})
        assert False, "expected ValueError"
    except ValueError:
        pass


def test_dijkstra():
    W = {"s": [("a", 1), ("b", 4)], "a": [("b", 2)], "b": []}
    assert graphs.dijkstra(W, "s") == {"s": 0, "a": 1, "b": 3}


def test_bipartite():
    assert graphs.is_bipartite({"a": ["b"], "b": ["a"]})
    assert not graphs.is_bipartite({"a": ["b", "c"], "b": ["a", "c"], "c": ["a", "b"]})


# ---------------------------------------------------------------- combinatorics
def test_choose():
    assert comb.n_choose_k(52, 5) == 2598960
    assert comb.n_choose_k(10, 0) == 1
    assert comb.n_choose_k(5, 7) == 0


def test_stirling_and_bell():
    assert comb.stirling2(4, 2) == 7
    assert comb.bell(5) == 52
    # Bell(n) = sum_k S(n, k)
    assert comb.bell(6) == sum(comb.stirling2(6, k) for k in range(7))


def test_catalan_and_derangements():
    assert [comb.catalan(n) for n in range(6)] == [1, 1, 2, 5, 14, 42]
    assert [comb.derangements(n) for n in range(6)] == [1, 0, 1, 2, 9, 44]


# ---------------------------------------------------------------- logic
def test_tautologies():
    assert logic.is_tautology("p | ~p")
    assert logic.is_tautology("(p -> q) & (q -> r) -> (p -> r)")  # hypothetical syllogism
    assert not logic.is_tautology("p -> q")


def test_de_morgan():
    assert logic.are_equivalent("~(p & q)", "~p | ~q")
    assert logic.are_equivalent("~(p | q)", "~p & ~q")


def test_satisfiability():
    assert logic.is_satisfiable("p & q")
    assert not logic.is_satisfiable("p & ~p")


def test_implication_right_assoc():
    # p -> q -> r parses as p -> (q -> r)
    assert logic.are_equivalent("p -> q -> r", "p -> (q -> r)")


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn()
        print(f"ok: {fn.__name__}")
    print(f"\nall {len(fns)} tests passed")
