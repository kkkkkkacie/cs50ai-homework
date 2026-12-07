"""CS50AI Project 5 — Neural Networks — Traffic

Value iteration for a grid-world Markov decision process.
The driver intends to move in a direction, but with 80% probability goes that
way and with 10% each goes to the left or right of the intended direction.
"""

import sys

DIRECTIONS = {
    "N": (-1, 0),
    "E": (0, 1),
    "S": (1, 0),
    "W": (0, -1),
}
LEFT = {"N": "W", "W": "S", "S": "E", "E": "N"}
RIGHT = {"N": "E", "E": "S", "S": "W", "W": "N"}


def read_grid(path):
    with open(path) as f:
        lines = [line.rstrip("\n") for line in f]
    height = len(lines)
    width = max(len(l) for l in lines)
    rewards = {}
    terminals = set()
    for i, line in enumerate(lines):
        for j in range(width):
            ch = line[j] if j < len(line) else "#"
            if ch == "#":
                continue
            if ch == "_":
                rewards[(i, j)] = -1          # ordinary step cost
            else:
                rewards[(i, j)] = float(ch)   # terminal reward
                terminals.add((i, j))
    return rewards, terminals, width, height


def transition(rewards, state, action, width, height):
    """Return list of (probability, next_state) for an intended action."""
    outcomes = [(0.8, action), (0.1, LEFT[action]), (0.1, RIGHT[action])]
    result = []
    for prob, direction in outcomes:
        di, dj = DIRECTIONS[direction]
        nxt = (state[0] + di, state[1] + dj)
        if nxt not in rewards:          # wall or out of bounds
            nxt = state
        result.append((prob, nxt))
    return result


def value_iteration(rewards, terminals, width, height, gamma=0.9, epsilon=0.001):
    values = {s: 0.0 for s in rewards}
    while True:
        new_values = {}
        for state in rewards:
            if state in terminals:
                new_values[state] = rewards[state]
                continue
            best = -float("inf")
            for action in DIRECTIONS:
                expected = sum(
                    p * (rewards[next_s] + gamma * values[next_s])
                    for p, next_s in transition(rewards, state, action, width, height)
                )
                best = max(best, expected)
            new_values[state] = best
        delta = max(abs(new_values[s] - values[s]) for s in rewards)
        values = new_values
        if delta < epsilon:
            break
    return values


def best_policy(rewards, terminals, width, height, values):
    policy = {}
    for state in rewards:
        if state in terminals:
            policy[state] = None
            continue
        best_action, best_score = None, -float("inf")
        for action in DIRECTIONS:
            score = sum(
                p * (rewards[next_s] + 0.9 * values[next_s])
                for p, next_s in transition(rewards, state, action, width, height)
            )
            if score > best_score:
                best_action, best_score = action, score
        policy[state] = best_action
    return policy


SAMPLE_GRID = """\
_ _ _ _
_ # _ 1
_ _ _ -1
"""


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else None
    terminals = set()
    if path:
        rewards, terminals, width, height = read_grid(path)
    else:
        # build from sample string
        lines = [l for l in SAMPLE_GRID.strip().splitlines()]
        rewards, width, height = {}, max(len(l.split()) for l in lines), len(lines)
        for i, line in enumerate(lines):
            for j, ch in enumerate(line.split()):
                if ch == "#":
                    continue
                rewards[(i, j)] = -1.0 if ch == "_" else float(ch)
                if ch != "_":
                    terminals.add((i, j))

    values = value_iteration(rewards, terminals, width, height)
    policy = best_policy(rewards, terminals, width, height, values)
    print("Optimal policy:")
    for i in range(height):
        row = []
        for j in range(width):
            row.append(policy.get((i, j), "#") or "T")
        print(" ".join(row))
    print("\nState values:")
    for state in sorted(rewards):
        print(f"  {state}: {values[state]:.2f}")


if __name__ == "__main__":
    main()
