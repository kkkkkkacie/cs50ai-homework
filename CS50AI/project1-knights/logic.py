"""Propositional logic utilities for CS50AI Project 1 — Knowledge — Knights.

Represents sentences with Symbol, Not, And, Or, Implication, Biconditional.
model_check uses brute-force truth-table enumeration.
"""


class Symbol:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        return isinstance(other, Symbol) and self.name == other.name

    def __hash__(self):
        return hash(("symbol", self.name))

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Symbol({self.name!r})"


class Not:
    def __init__(self, operand):
        self.operand = operand

    def __eq__(self, other):
        return isinstance(other, Not) and self.operand == other.operand

    def __hash__(self):
        return hash(("not", self.operand))

    def __str__(self):
        return f"¬{self.operand}"


class And:
    def __init__(self, *operands):
        self.operands = tuple(operands)

    def __eq__(self, other):
        return isinstance(other, And) and self.operands == other.operands

    def __hash__(self):
        return hash(("and", self.operands))

    def __str__(self):
        return " ∧ ".join(str(o) for o in self.operands)


class Or:
    def __init__(self, *operands):
        self.operands = tuple(operands)

    def __eq__(self, other):
        return isinstance(other, Or) and self.operands == other.operands

    def __hash__(self):
        return hash(("or", self.operands))

    def __str__(self):
        return " ∨ ".join(str(o) for o in self.operands)


class Implication:
    def __init__(self, antecedent, consequent):
        self.antecedent = antecedent
        self.consequent = consequent

    def __eq__(self, other):
        return (isinstance(other, Implication)
                and self.antecedent == other.antecedent
                and self.consequent == other.consequent)

    def __hash__(self):
        return hash(("impl", self.antecedent, self.consequent))

    def __str__(self):
        return f"({self.antecedent} → {self.consequent})"


class Biconditional:
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def __eq__(self, other):
        return (isinstance(other, Biconditional)
                and self.left == other.left and self.right == other.right)

    def __hash__(self):
        return hash(("bicond", self.left, self.right))

    def __str__(self):
        return f"({self.left} ↔ {self.right})"


def evaluate(sentence, model):
    """Recursively evaluate a sentence under a model (dict Symbol -> bool)."""
    if isinstance(sentence, Symbol):
        return model.get(sentence, False)
    if isinstance(sentence, Not):
        return not evaluate(sentence.operand, model)
    if isinstance(sentence, And):
        return all(evaluate(o, model) for o in sentence.operands)
    if isinstance(sentence, Or):
        return any(evaluate(o, model) for o in sentence.operands)
    if isinstance(sentence, Implication):
        return (not evaluate(sentence.antecedent, model)) or evaluate(sentence.consequent, model)
    if isinstance(sentence, Biconditional):
        return evaluate(sentence.left, model) == evaluate(sentence.right, model)
    raise TypeError(f"Unknown sentence type: {type(sentence)}")


def symbols(sentence):
    if isinstance(sentence, Symbol):
        return {sentence}
    if isinstance(sentence, Not):
        return symbols(sentence.operand)
    if isinstance(sentence, (And, Or)):
        out = set()
        for o in sentence.operands:
            out |= symbols(o)
        return out
    if isinstance(sentence, Implication):
        return symbols(sentence.antecedent) | symbols(sentence.consequent)
    if isinstance(sentence, Biconditional):
        return symbols(sentence.left) | symbols(sentence.right)
    return set()


def model_check(knowledge, query):
    """Return True if knowledge entails query (brute-force over all models)."""
    syms = list(symbols(knowledge) | symbols(query))

    def check_all(i, model):
        if i == len(syms):
            if not evaluate(knowledge, model):
                return True            # this model is not a model of KB -> vacuous
            return evaluate(query, model)
        sym = syms[i]
        for value in (False, True):
            model[sym] = value
            if not check_all(i + 1, model):
                return False
            del model[sym]
        return True

    return check_all(0, {})
