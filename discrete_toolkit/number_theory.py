"""Number theory: gcd, extended Euclid, modular arithmetic, primality, CRT."""

from __future__ import annotations


def gcd(a: int, b: int) -> int:
    """Euclidean algorithm."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Return (g, x, y) such that a*x + b*y = g = gcd(a, b)."""
    old_r, r = a, b
    old_x, x = 1, 0
    old_y, y = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_x, x = x, old_x - q * x
        old_y, y = y, old_y - q * y
    return old_r, old_x, old_y


def mod_inverse(a: int, m: int) -> int:
    """Multiplicative inverse of a mod m. Raises if gcd(a, m) != 1."""
    g, x, _ = extended_gcd(a % m, m)
    if g != 1:
        raise ValueError(f"{a} has no inverse mod {m} (gcd = {g})")
    return x % m


def mod_pow(base: int, exp: int, mod: int) -> int:
    """Fast modular exponentiation by repeated squaring. O(log exp)."""
    if exp < 0:
        return mod_pow(mod_inverse(base, mod), -exp, mod)
    result = 1
    base %= mod
    while exp:
        if exp & 1:
            result = result * base % mod
        base = base * base % mod
        exp >>= 1
    return result


def is_prime(n: int) -> bool:
    """Deterministic Miller-Rabin, correct for all n < 3,317,044,064,679,887,385,961,981."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = mod_pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def prime_factorization(n: int) -> dict[int, int]:
    """Trial division. Returns {prime: exponent}."""
    if n < 2:
        raise ValueError("n must be >= 2")
    factors: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def euler_phi(n: int) -> int:
    """Euler's totient via the product formula."""
    if n == 1:
        return 1
    result = n
    for p in prime_factorization(n):
        result -= result // p
    return result


def crt(remainders: list[int], moduli: list[int]) -> int:
    """Chinese Remainder Theorem for pairwise-coprime moduli.

    Returns the unique x mod prod(moduli) with x ≡ r_i (mod m_i).
    """
    if len(remainders) != len(moduli):
        raise ValueError("remainders and moduli must have equal length")
    x, M = 0, 1
    for r, m in zip(remainders, moduli):
        g, p, _ = extended_gcd(M, m)
        if g != 1:
            raise ValueError("moduli must be pairwise coprime")
        x = (x + (r - x) * p % m * M) % (M * m)
        M *= m
    return x % M
