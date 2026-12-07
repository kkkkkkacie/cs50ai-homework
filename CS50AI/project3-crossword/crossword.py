"""CS50AI Project 3 — Optimization — Crossword

Data structures for the crossword puzzle: a Variable is a slot (across or
down) in the grid, and Crossword loads the structure and word list.
"""

import sys
from functools import lru_cache


class Variable:
    """A slot in the crossword: a sequence of cells across or down."""

    def __init__(self, i, j, across, length, structure):
        self.i = i          # starting row
        self.j = j          # starting column
        self.across = across
        self.length = length
        self.cells = tuple(
            (i, j + k) if across else (i + k, j) for k in range(length)
        )
        self._structure = structure

    @property
    def name(self):
        return f"{self.i},{self.j} {'across' if self.across else 'down'}"

    def __hash__(self):
        return hash((self.i, self.j, self.across, self.length))

    def __eq__(self, other):
        return (isinstance(other, Variable)
                and (self.i, self.j, self.across, self.length)
                == (other.i, other.j, other.across, other.length))

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Variable({self.name})"


class Crossword:
    def __init__(self, structure_file, words_file):
        with open(structure_file) as f:
            contents = [line.strip() for line in f]
        self.height = len(contents)
        self.width = max(len(line) for line in contents)
        self.structure = []
        for i in range(self.height):
            row = []
            for j in range(self.width):
                row.append(contents[i][j] if j < len(contents[i]) and contents[i][j] != "#" else False)
            self.structure.append(row)

        with open(words_file) as f:
            self.words = {line.strip().upper() for line in f if len(line.strip()) > 1}

        self.variables = set()
        for i in range(self.height):
            for j in range(self.width):
                if not self.structure[i][j]:
                    continue
                if (j == 0 or not self.structure[i][j - 1]) and (
                    j + 1 < self.width and self.structure[i][j + 1]
                ):
                    length = 1
                    while j + length < self.width and self.structure[i][j + length]:
                        length += 1
                    self.variables.add(Variable(i, j, True, length, self.structure))
                if (i == 0 or not self.structure[i - 1][j]) and (
                    i + 1 < self.height and self.structure[i + 1][j]
                ):
                    length = 1
                    while i + length < self.height and self.structure[i + length][j]:
                        length += 1
                    self.variables.add(Variable(i, j, False, length, self.structure))

    @lru_cache(maxsize=None)
    def neighbors(self, var):
        result = set()
        for other in self.variables:
            if var == other:
                continue
            if set(var.cells) & set(other.cells):
                result.add(other)
        return result

    def domains(self):
        return {v: {w for w in self.words if len(w) == v.length} for v in self.variables}

    def show(self, assignment):
        grid = [["#" if not self.structure[i][j] else " " for j in range(self.width)]
                for i in range(self.height)]
        for var, word in assignment.items():
            for (i, j), ch in zip(var.cells, word):
                grid[i][j] = ch
        for row in grid:
            print("".join(row))
