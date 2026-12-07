"""CS50AI Project 1 — Knowledge — Minesweeper (logic-based solver)

Uses sentences of the form "among these cells, exactly count are mines" plus
simple logical inference to find safe moves and flag mines.
"""
from itertools import combinations


class Sentence:
    """A constraint: exactly `count` of `cells` are mines."""

    def __init__(self, cells, count):
        self.cells = set(cells)
        self.count = count

    def __eq__(self, other):
        return isinstance(other, Sentence) and self.cells == other.cells and self.count == other.count

    def __hash__(self):
        return hash((frozenset(self.cells), self.count))

    def __str__(self):
        return f"{self.count} of {sorted(self.cells)} are mines"

    def __repr__(self):
        return f"Sentence({sorted(self.cells)}, {self.count})"


def infer(knowledge, cell, count):
    """Try to derive new sentences from knowledge plus (cell == count)."""
    new = set()
    subset = {c for c in knowledge if cell in c.cells}
    combination_sets = [subset]

    # Subsets of size 1..len(subset) (limit to keep it fast)
    for i in range(1, min(len(subset), 6) + 1):
        combination_sets.extend(combinations(subset, i))

    for comb in combination_sets:
        comb = set(comb)
        cells = set().union(*(s.cells for s in comb)) if comb else set()
        mines = sum(s.count for s in comb)
        if cell in cells:
            cells.discard(cell)
            mines -= count
        if cells:
            new.add(Sentence(cells, mines))
    return new - knowledge


class Minesweeper:
    def __init__(self, width, height, mines, reveal_fn=None, flag_fn=None):
        self.width = width
        self.height = height
        self.mines = set(mines)
        self.revealed = set()
        self.flags = set()
        self.safe = set()          # 已推断为安全的格子（即使已从句子中消去）
        self.knowledge = []
        self.reveal_fn = reveal_fn or (lambda c: None)
        self.flag_fn = flag_fn or (lambda c: None)

    def neighbors(self, cell):
        x, y = cell
        return {(i, j) for i in range(max(0, x - 1), min(self.width, x + 2))
                for j in range(max(0, y - 1), min(self.height, y + 2))
                if (i, j) != cell}

    def reveal(self, cell):
        if cell in self.revealed or cell in self.flags:
            return
        self.revealed.add(cell)
        self.reveal_fn(cell)
        if cell in self.mines:
            raise RuntimeError(f"Boom! Mine at {cell}")
        neighbors = self.neighbors(cell)
        count = len(neighbors & self.mines)
        unknown = neighbors - self.revealed
        self.knowledge.append(Sentence(unknown, count))

    def mark_mine(self, cell):
        if cell in self.flags:
            return
        self.flags.add(cell)
        self.flag_fn(cell)
        for s in self.knowledge:
            if cell in s.cells:
                s.cells.remove(cell)
                s.count -= 1

    def mark_safe(self, cell):
        self.safe.add(cell)
        for s in self.knowledge:
            if cell in s.cells:
                s.cells.remove(cell)

    def update_knowledge(self):
        """Infer mines/safes and add derived sentences until no change."""
        changed = True
        while changed:
            changed = False
            for s in list(self.knowledge):
                if not s.cells:
                    continue
                if s.count == 0:
                    for c in list(s.cells):
                        if c not in self.revealed and c not in self.flags:
                            self.mark_safe(c)
                            changed = True
                elif s.count == len(s.cells):
                    for c in list(s.cells):
                        if c not in self.flags:
                            self.mark_mine(c)
                            changed = True
            # add inferences from flag/safe assumptions
            extra = set()
            for s in list(self.knowledge):
                if len(s.cells) == 1:
                    c = next(iter(s.cells))
                    if s.count == 1:
                        extra |= infer(self.knowledge, c, 1)
                    elif s.count == 0:
                        extra |= infer(self.knowledge, c, 0)
            for s in extra:
                if s not in self.knowledge and s.cells:
                    self.knowledge.append(s)
                    changed = True

    def safe_moves(self):
        safe = set(self.safe)
        for s in self.knowledge:
            if s.count == 0:
                safe |= s.cells
        return safe - self.revealed - self.flags

    def solve(self, first_cell=(0, 0)):
        self.reveal(first_cell)
        while len(self.revealed) + len(self.flags) < self.width * self.height:
            self.update_knowledge()
            safe = self.safe_moves()
            progressed = False
            for c in safe:
                if c not in self.revealed and c not in self.flags:
                    self.reveal(c)
                    progressed = True
                    break
            if not progressed:
                break   # stuck: would need guessing
        return self.revealed, self.flags
