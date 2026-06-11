"""Propositional logic: parse expressions, generate truth tables, check
tautology/satisfiability/equivalence.

Grammar (precedence low to high):
    expr    := iff
    iff     := implies ('<->' implies)*
    implies := or ('->' or)*        (right-associative)
    or      := and ('|' and)*
    and     := not ('&' not)*
    not     := '~' not | atom
    atom    := variable | '(' expr ')'
"""

from __future__ import annotations

import itertools
import re

_TOKEN = re.compile(r"\s*(<->|->|[~&|()]|[A-Za-z_][A-Za-z0-9_]*)")


def tokenize(s: str) -> list[str]:
    tokens, pos = [], 0
    while pos < len(s):
        m = _TOKEN.match(s, pos)
        if not m:
            raise SyntaxError(f"bad token at: {s[pos:]!r}")
        tokens.append(m.group(1))
        pos = m.end()
    return tokens


class Parser:
    def __init__(self, tokens: list[str]):
        self.tokens = tokens
        self.pos = 0

    def peek(self) -> str | None:
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def eat(self, tok: str | None = None) -> str:
        cur = self.peek()
        if cur is None or (tok is not None and cur != tok):
            raise SyntaxError(f"expected {tok!r}, got {cur!r}")
        self.pos += 1
        return cur

    def parse(self):
        node = self.iff()
        if self.peek() is not None:
            raise SyntaxError(f"unexpected token {self.peek()!r}")
        return node

    def iff(self):
        node = self.implies()
        while self.peek() == "<->":
            self.eat()
            node = ("iff", node, self.implies())
        return node

    def implies(self):
        node = self.or_()
        if self.peek() == "->":
            self.eat()
            return ("implies", node, self.implies())  # right-assoc
        return node

    def or_(self):
        node = self.and_()
        while self.peek() == "|":
            self.eat()
            node = ("or", node, self.and_())
        return node

    def and_(self):
        node = self.not_()
        while self.peek() == "&":
            self.eat()
            node = ("and", node, self.not_())
        return node

    def not_(self):
        if self.peek() == "~":
            self.eat()
            return ("not", self.not_())
        return self.atom()

    def atom(self):
        if self.peek() == "(":
            self.eat()
            node = self.iff()
            self.eat(")")
            return node
        tok = self.eat()
        if not tok.isidentifier():
            raise SyntaxError(f"expected variable, got {tok!r}")
        return ("var", tok)


def parse(expr: str):
    return Parser(tokenize(expr)).parse()


def variables(node) -> list[str]:
    """Sorted list of variable names in the AST."""
    out: set[str] = set()

    def walk(n):
        if n[0] == "var":
            out.add(n[1])
        else:
            for child in n[1:]:
                walk(child)

    walk(node)
    return sorted(out)


def evaluate(node, env: dict[str, bool]) -> bool:
    op = node[0]
    if op == "var":
        return env[node[1]]
    if op == "not":
        return not evaluate(node[1], env)
    a = evaluate(node[1], env)
    b = evaluate(node[2], env)
    if op == "and":
        return a and b
    if op == "or":
        return a or b
    if op == "implies":
        return (not a) or b
    if op == "iff":
        return a == b
    raise ValueError(f"unknown op {op}")


def truth_table(expr: str) -> tuple[list[str], list[tuple]]:
    """Return (variable_names, rows). Each row is (values..., result)."""
    ast = parse(expr)
    vs = variables(ast)
    rows = []
    for values in itertools.product([False, True], repeat=len(vs)):
        env = dict(zip(vs, values))
        rows.append((*values, evaluate(ast, env)))
    return vs, rows


def is_tautology(expr: str) -> bool:
    _, rows = truth_table(expr)
    return all(row[-1] for row in rows)


def is_satisfiable(expr: str) -> bool:
    _, rows = truth_table(expr)
    return any(row[-1] for row in rows)


def are_equivalent(expr1: str, expr2: str) -> bool:
    return is_tautology(f"({expr1}) <-> ({expr2})")


def format_truth_table(expr: str) -> str:
    vs, rows = truth_table(expr)
    header = vs + [expr]
    widths = [max(len(h), 1) for h in header]
    lines = [" | ".join(h.ljust(w) for h, w in zip(header, widths))]
    lines.append("-+-".join("-" * w for w in widths))
    for row in rows:
        cells = ["T" if v else "F" for v in row]
        lines.append(" | ".join(c.ljust(w) for c, w in zip(cells, widths)))
    return "\n".join(lines)
