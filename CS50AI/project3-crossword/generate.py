"""CS50AI Project 3 - Crossword generator (CSP solver).

AC-3 for arc consistency, then backtracking search with:
  - minimum remaining values (MRV)
  - degree heuristic
  - forward checking
"""
import sys

from crossword import Crossword, Variable


class CrosswordCreator:
    def __init__(self, crossword):
        self.crossword = crossword
        self.domains = crossword.domains()

    def solve(self):
        # 先在副本上做节点一致性与 AC-3 弧一致性预处理，再回溯搜索。
        domains = self.copy_domains()
        self.enforce_node_consistency(domains)
        if not self.ac3(domains):
            return False
        return self.backtrack(domains)

    def copy_domains(self):
        return {v: set(d) for v, d in self.domains.items()}

    def enforce_node_consistency(self, domains=None):
        domains = domains if domains is not None else self.domains
        for var in domains:
            domains[var] = {w for w in domains[var] if len(w) == var.length}

    def revise(self, x, y, domains):
        revised = False
        for word_x in list(domains[x]):
            if not any(self.consistent(x, word_x, y, word_y)
                       for word_y in domains[y]):
                domains[x].remove(word_x)
                revised = True
        return revised

    def consistent(self, x, word_x, y, word_y):
        # no same word for different variables
        if x != y and word_x == word_y:
            return False
        # overlapping cells must agree
        for (i, j), ch in zip(x.cells, word_x):
            if (i, j) in y.cells:
                idx = y.cells.index((i, j))
                if word_y[idx] != ch:
                    return False
        return True

    def ac3(self, domains, arcs=None):
        if arcs is None:
            arcs = [(x, y) for x in domains for y in self.crossword.neighbors(x)]
        queue = list(arcs)
        while queue:
            x, y = queue.pop(0)
            if self.revise(x, y, domains):
                if not domains[x]:
                    return False
                for z in self.crossword.neighbors(x) - {y}:
                    queue.append((z, x))
        return True

    def assignment_complete(self, assignment, domains):
        return set(assignment) == set(domains)

    def consistent_assignment(self, var, word, assignment, domains):
        for other, other_word in assignment.items():
            if not self.consistent(var, word, other, other_word):
                return False
        return True

    def order_domain_values(self, var, assignment, domains):
        """Least-constraining value: fewest eliminated values in neighbors."""
        def count_eliminations(word):
            count = 0
            for neighbor in self.crossword.neighbors(var):
                if neighbor in assignment:
                    continue
                for nword in domains[neighbor]:
                    if not self.consistent(var, word, neighbor, nword):
                        count += 1
            return count
        return sorted(domains[var], key=count_eliminations)

    def select_unassigned_variable(self, assignment, domains):
        unassigned = [v for v in domains if v not in assignment]
        # MRV, tie-break by degree
        return min(unassigned, key=lambda v: (len(domains[v]),
                                              -len(self.crossword.neighbors(v))))

    def backtrack(self, domains, assignment=None):
        if assignment is None:
            assignment = {}
        if self.assignment_complete(assignment, domains):
            return assignment

        var = self.select_unassigned_variable(assignment, domains)
        for word in self.order_domain_values(var, assignment, domains):
            if not self.consistent_assignment(var, word, assignment, domains):
                continue
            # 每层递归使用独立副本，避免 forward checking 污染回溯状态
            next_domains = {v: set(d) for v, d in domains.items()}
            next_domains[var] = {word}
            assignment[var] = word
            if self.forward_check(var, next_domains) is not False:
                result = self.backtrack(next_domains, assignment)
                if result is not False:
                    return result
            del assignment[var]
        return False

    def forward_check(self, assigned_var, domains):
        """Remove inconsistent values from neighbors; return False on empty domain."""
        for neighbor in self.crossword.neighbors(assigned_var):
            if neighbor in domains and len(domains[neighbor]) > 0:
                word = next(iter(domains[assigned_var]))
                domains[neighbor] = {
                    w for w in domains[neighbor]
                    if self.consistent(assigned_var, word, neighbor, w)
                }
                if not domains[neighbor]:
                    return False
        return True


def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 generate.py structure.txt words.txt")
    xword = Crossword(sys.argv[1], sys.argv[2])
    creator = CrosswordCreator(xword)
    solution = creator.solve()
    if solution is False:
        print("No solution found.")
    else:
        xword.show(solution)


if __name__ == "__main__":
    main()
