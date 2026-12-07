"""CS50AI Project 4 — Learning — Nim (Q-learning)

Train an agent to play Nim by self-play. State is a tuple of pile sizes;
an action is (pile_index, number_to_remove), removing 1..max from one pile.
The player who takes the last object wins.
"""

import random
from collections import defaultdict


def initial_state(piles):
    return tuple(piles)


def actions(state):
    out = []
    for i, count in enumerate(state):
        for n in range(1, count + 1):
            out.append((i, n))
    return out


def result(state, action):
    i, n = action
    new = list(state)
    new[i] -= n
    return tuple(new)


def terminal(state):
    return all(c == 0 for c in state)


def utility(state, player_just_moved):
    """Return +1 if the player who just moved won, -1 otherwise."""
    return 1 if terminal(state) else 0


class NimAgent:
    def __init__(self, alpha=0.5, gamma=0.9, epsilon=0.2):
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.q = defaultdict(lambda: defaultdict(float))

    def choose_action(self, state):
        acts = actions(state)
        if not acts:
            return None
        if random.random() < self.epsilon:
            return random.choice(acts)
        return max(acts, key=lambda a: self.q[state][a])

    def update(self, state, action, next_state, reward):
        old = self.q[state][action]
        best_next = max((self.q[next_state][a] for a in actions(next_state)), default=0.0)
        target = reward + self.gamma * best_next
        self.q[state][action] = old + self.alpha * (target - old)


def train(piles, episodes=10000):
    agent = NimAgent()
    for _ in range(episodes):
        state = initial_state(piles)
        history = []          # (state, action, player_index)
        player = 0
        while not terminal(state):
            action = agent.choose_action(state)
            history.append((state, action, player))
            state = result(state, action)
            player ^= 1
        # winner is the player who made the last move
        winner = player ^ 1
        for s, a, p in history:
            agent.update(s, a, state, 1 if p == winner else -1)
    return agent


def optimal_move(state):
    """Nim optimal move via nim-sum (for testing the learned agent)."""
    xor = 0
    for c in state:
        xor ^= c
    if xor == 0:
        return random.choice(actions(state))   # losing position
    for i, c in enumerate(state):
        target = c ^ xor
        if target < c:
            return (i, c - target)
    return random.choice(actions(state))


def play_against_optimal(agent, piles):
    state = initial_state(piles)
    player = 0        # 0 = learned agent
    while not terminal(state):
        if player == 0:
            move = agent.choose_action(state)
        else:
            move = optimal_move(state)
        state = result(state, move)
        player ^= 1
    return "learned" if player == 1 else "optimal"   # last mover wins


if __name__ == "__main__":
    piles = (3, 4, 5)
    agent = train(piles, episodes=8000)
    wins = sum(play_against_optimal(agent, piles) == "learned" for _ in range(100))
    print(f"Learned agent beat optimal player {wins}/100 times")
    print("Sample greedy move from (3,4,5):", agent.choose_action((3, 4, 5)))
