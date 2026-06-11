"""Command-line interface for discrete-toolkit.

Examples:
    python -m discrete_toolkit.cli truth-table "(p -> q) & (q -> r) -> (p -> r)"
    python -m discrete_toolkit.cli is-prime 1000000007
    python -m discrete_toolkit.cli factor 5040
    python -m discrete_toolkit.cli choose 52 5
    python -m discrete_toolkit.cli crt 2,3,2 3,5,7
"""

from __future__ import annotations

import argparse

from . import combinatorics as comb
from . import logic
from . import number_theory as nt


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="discrete-toolkit")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("truth-table", help="print a truth table")
    p.add_argument("expr", help="e.g. '(p & q) -> r' (ops: ~ & | -> <->)")

    p = sub.add_parser("tautology", help="check if an expression is a tautology")
    p.add_argument("expr")

    p = sub.add_parser("is-prime", help="Miller-Rabin primality test")
    p.add_argument("n", type=int)

    p = sub.add_parser("factor", help="prime factorization")
    p.add_argument("n", type=int)

    p = sub.add_parser("phi", help="Euler's totient")
    p.add_argument("n", type=int)

    p = sub.add_parser("choose", help="binomial coefficient C(n, k)")
    p.add_argument("n", type=int)
    p.add_argument("k", type=int)

    p = sub.add_parser("catalan", help="n-th Catalan number")
    p.add_argument("n", type=int)

    p = sub.add_parser("crt", help="Chinese Remainder Theorem")
    p.add_argument("remainders", help="comma-separated, e.g. 2,3,2")
    p.add_argument("moduli", help="comma-separated, e.g. 3,5,7")

    args = parser.parse_args(argv)

    if args.cmd == "truth-table":
        print(logic.format_truth_table(args.expr))
    elif args.cmd == "tautology":
        print("tautology" if logic.is_tautology(args.expr) else "NOT a tautology")
    elif args.cmd == "is-prime":
        print("prime" if nt.is_prime(args.n) else "composite")
    elif args.cmd == "factor":
        factors = nt.prime_factorization(args.n)
        print(" * ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(factors.items())))
    elif args.cmd == "phi":
        print(nt.euler_phi(args.n))
    elif args.cmd == "choose":
        print(comb.n_choose_k(args.n, args.k))
    elif args.cmd == "catalan":
        print(comb.catalan(args.n))
    elif args.cmd == "crt":
        rs = [int(x) for x in args.remainders.split(",")]
        ms = [int(x) for x in args.moduli.split(",")]
        x = nt.crt(rs, ms)
        print(f"x = {x} (mod {__import__('math').prod(ms)})")


if __name__ == "__main__":
    main()
