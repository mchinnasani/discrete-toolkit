"""Combinatorics: counting functions with exact integer arithmetic."""

from __future__ import annotations


def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result


def n_choose_k(n: int, k: int) -> int:
    """Binomial coefficient C(n, k), multiplicative method (no big factorials)."""
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    result = 1
    for i in range(k):
        result = result * (n - i) // (i + 1)
    return result


def permutations(n: int, k: int) -> int:
    """P(n, k) = n! / (n-k)!"""
    if k < 0 or k > n:
        return 0
    result = 1
    for i in range(n, n - k, -1):
        result *= i
    return result


def stirling2(n: int, k: int) -> int:
    """Stirling numbers of the second kind: partitions of n items into k
    non-empty unlabeled blocks. Computed by the standard recurrence
    S(n,k) = k*S(n-1,k) + S(n-1,k-1)."""
    if n == k == 0:
        return 1
    if n == 0 or k == 0 or k > n:
        return 0
    row = [1] + [0] * k
    for _ in range(n):
        new = [0] * (k + 1)
        for j in range(1, k + 1):
            new[j] = j * row[j] + row[j - 1]
        row = new
        row[0] = 0
    return row[k]


def bell(n: int) -> int:
    """Bell number B(n): total set partitions of n items (Bell triangle)."""
    if n == 0:
        return 1
    row = [1]
    for _ in range(n - 1):
        new = [row[-1]]
        for x in row:
            new.append(new[-1] + x)
        row = new
    return row[-1]


def catalan(n: int) -> int:
    """Catalan number C_n = C(2n, n) / (n + 1)."""
    return n_choose_k(2 * n, n) // (n + 1)


def derangements(n: int) -> int:
    """Number of permutations with no fixed points: D(n) = (n-1)(D(n-1)+D(n-2))."""
    if n == 0:
        return 1
    if n == 1:
        return 0
    a, b = 1, 0  # D(0), D(1)
    for k in range(2, n + 1):
        a, b = b, (k - 1) * (b + a)
    return b
