# discrete-toolkit

A pure-Python library and CLI for discrete mathematics: number theory, graph algorithms, combinatorics, and propositional logic. Zero dependencies. Built while tutoring CSE 16 (Applied Discrete Mathematics) at UC Santa Cruz — every algorithm here is one I've explained at a whiteboard.

## What's inside

**Number theory** (`number_theory.py`) — Euclidean & extended Euclidean algorithm, modular inverse, fast modular exponentiation, deterministic Miller–Rabin primality (correct past 3×10²⁴), prime factorization, Euler's totient, Chinese Remainder Theorem.

**Graphs** (`graphs.py`) — BFS/DFS, Kahn's topological sort with cycle detection, Dijkstra, bipartiteness check, connected components.

**Combinatorics** (`combinatorics.py`) — binomial coefficients (overflow-free multiplicative method), permutations, Stirling numbers of the second kind, Bell numbers, Catalan numbers, derangements.

**Logic** (`logic.py`) — a recursive-descent parser for propositional formulas (`~ & | -> <->` with correct precedence and right-associative implication), truth-table generation, tautology/satisfiability/equivalence checking.

## CLI

```bash
$ python -m discrete_toolkit.cli truth-table "(p -> q) & (q -> r) -> (p -> r)"
p | q | r | (p -> q) & (q -> r) -> (p -> r)
--+---+---+---------------------------------
F | F | F | T
...

$ python -m discrete_toolkit.cli is-prime 1000000007
prime

$ python -m discrete_toolkit.cli crt 2,3,2 3,5,7
x = 23 (mod 105)

$ python -m discrete_toolkit.cli choose 52 5
2598960
```

## Library

```python
from discrete_toolkit import number_theory as nt, logic, graphs

nt.crt([2, 3, 2], [3, 5, 7])            # 23
logic.are_equivalent("~(p & q)", "~p | ~q")  # True (De Morgan)
graphs.dijkstra({"s": [("a", 1), ("b", 4)], "a": [("b", 2)], "b": []}, "s")
```

## Tests

```bash
python tests/test_toolkit.py    # or: python -m pytest
```

20 tests cover Bézout's identity, Carmichael numbers (561 correctly rejected as composite), cycle detection, De Morgan's laws, and identities like Bell(n) = Σₖ S(n,k).
