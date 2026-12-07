"""CS50AI Project 1 — Knowledge — Knights (Knights and Knaves puzzle)

Knights always tell the truth, knaves always lie.
Given a set of statements of the form 'A says ...', determine who is a knight
and who is a knave, or report that no consistent assignment exists.

Usage:
    python3 knights.py puzzle.txt
    python3 knights.py            # interactive, one statement per line, blank to finish
"""
import re
import sys

from logic import Symbol, Not, And, Or, Implication, Biconditional, model_check


def parse(line):
    """Parse 'A says B is a knight' -> (speaker, subject, is_knight)."""
    line = line.strip().rstrip(".")
    m = re.fullmatch(
        r"([A-Z]) says (?:I am|([A-Z]) is) a (knight|knave)", line, re.IGNORECASE
    )
    if not m:
        raise ValueError(f"Cannot parse: {line!r}")
    speaker = m.group(1).upper()
    subject = (m.group(2) or m.group(1)).upper()
    is_knight = m.group(3).lower() == "knight"
    return speaker, subject, is_knight


def knowledge_base(statements):
    """Build KB: for each speaker S, S_is_knight <-> (their statement is true)."""
    kb = []
    for speaker, subject, is_knight in statements:
        claim = Symbol(f"{subject}_is_knight")
        if not is_knight:
            claim = Not(claim)
        kb.append(Biconditional(Symbol(f"{speaker}_is_knight"), claim))
    return And(*kb) if kb else Symbol("__empty__")


def solve(statements):
    people = sorted({p for s in statements for p in (s[0], s[1])})
    if not people:
        return None, []
    kb = knowledge_base(statements)
    syms = [Symbol(f"{p}_is_knight") for p in people]
    result = {}
    for sym in syms:
        if model_check(kb, sym) and not model_check(kb, Not(sym)):
            result[sym.name] = True
        elif model_check(kb, Not(sym)) and not model_check(kb, sym):
            result[sym.name] = False
        else:
            result[sym.name] = None
    return people, result


def main():
    if len(sys.argv) == 2:
        with open(sys.argv[1]) as f:
            lines = [l for l in f if l.strip()]
    else:
        print("Enter statements (blank line to finish):")
        lines = []
        while True:
            line = input().strip()
            if not line:
                break
            lines.append(line)

    statements = [parse(l) for l in lines]
    people, result = solve(statements)
    if people is None:
        print("No statements given.")
        return
    if all(v is None for v in result.values()):
        print("No consistent assignment exists (or puzzle underdetermined).")
        return
    for name in people:
        v = result[f"{name}_is_knight"]
        if v is None:
            print(f"{name}: cannot determine")
        else:
            print(f"{name}: {'knight' if v else 'knave'}")


if __name__ == "__main__":
    main()
