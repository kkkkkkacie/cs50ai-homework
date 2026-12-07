"""CS50AI Project 6 — Language — Parser (CYK algorithm)

Parses a sentence with a context-free grammar in Chomsky Normal Form.
Rules file format (one rule per line):
    S -> NP VP
    NP -> "dog"
    N -> "dog" | "cat"          (alternatives separated by |)
"""

import sys
from collections import defaultdict


def load_rules(path):
    binary = defaultdict(set)     # (A,B) -> set of parents
    unary = defaultdict(set)      # word -> set of parents
    with open(path) as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if "->" not in line:
                continue
            left, right = [s.strip() for s in line.split("->", 1)]
            for alternative in right.split("|"):
                parts = alternative.strip().split()
                if len(parts) == 2:
                    binary[tuple(parts)].add(left)
                elif len(parts) == 1:
                    token = parts[0]
                    if token.startswith('"') and token.endswith('"'):
                        unary[token.strip('"')].add(left)
                    else:
                        # unit rule: treat as unary on the symbol itself
                        unary[token].add(left)
    return binary, unary


def parse(sentence, binary, unary):
    """Return (parse_tree, table) or (None, table)."""
    words = sentence.split()
    n = len(words)
    if n == 0:
        return None, {}
    table = defaultdict(set)      # (i,j) -> set of symbols spanning words[i:j]
    back = {}                     # (symbol,i,j) -> children

    for i, word in enumerate(words):
        table[(i, i + 1)] |= unary.get(word, set())
        for sym in unary.get(word, set()):
            back[(sym, i, i + 1)] = [word]

    for length in range(2, n + 1):
        for i in range(0, n - length + 1):
            j = i + length
            for k in range(i + 1, j):
                for left in table[(i, k)]:
                    for right in table[(k, j)]:
                        for parent in binary.get((left, right), set()):
                            table[(i, j)].add(parent)
                            back[(parent, i, j)] = [(left, i, k), (right, k, j)]

    if "S" not in table[(0, n)]:
        return None, table

    def build(sym, i, j):
        children = back.get((sym, i, j), [])
        if not children:
            return sym
        return (sym, [build(*c) if isinstance(c, tuple) else c for c in children])

    return build("S", 0, n), table


def format_tree(tree):
    if isinstance(tree, str):
        return tree
    sym, children = tree
    return f"[{sym} {' '.join(format_tree(c) for c in children)}]"


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 parser.py rules.txt")
    binary, unary = load_rules(sys.argv[1])
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        tree, _ = parse(line, binary, unary)
        print(format_tree(tree) if tree else "Not in the language.")


if __name__ == "__main__":
    main()
