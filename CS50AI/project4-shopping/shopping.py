"""CS50AI Project 4 — Learning — Shopping (Q-learning)

A small shopping environment: the agent visits items in order, each with a
price and a value. At each item it may buy (pay price, gain value) or skip.
Budget decreases when buying. Q-learning learns which items are worth buying.
"""

import random
from collections import defaultdict


class ShoppingEnvironment:
    def __init__(self, items, budget):
        self.items = items            # list of (price, value)
        self.budget = budget

    def initial_state(self):
        return (0, self.budget)

    def actions(self, state):
        idx, money = state
        if idx >= len(self.items):
            return []
        actions = [("skip", 0)]
        price, _ = self.items[idx]
        if price <= money:
            actions.append(("buy", price))
        return actions

    def result(self, state, action):
        idx, money = state
        kind, price = action
        if kind == "buy":
            money -= price
        return (idx + 1, money)

    def reward(self, state, action):
        idx, _ = state
        kind, _ = action
        if kind == "buy":
            _, value = self.items[idx]
            return value - self.items[idx][0]
        return 0

    def terminal(self, state):
        return state[0] >= len(self.items) or state[1] <= 0


class QLearningAgent:
    def __init__(self, env, alpha=0.5, gamma=0.9, epsilon=0.2):
        self.env = env
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.q = defaultdict(lambda: defaultdict(float))

    def get_q(self, state, action):
        return self.q[state][action]

    def max_q(self, state):
        actions = self.env.actions(state)
        return max((self.get_q(state, a) for a in actions), default=0.0)

    def choose_action(self, state):
        actions = self.env.actions(state)
        if not actions:
            return None
        if random.random() < self.epsilon:
            return random.choice(actions)
        return max(actions, key=lambda a: self.get_q(state, a))

    def train(self, episodes=2000):
        for _ in range(episodes):
            state = self.env.initial_state()
            while not self.env.terminal(state):
                action = self.choose_action(state)
                reward = self.env.reward(state, action)
                next_state = self.env.result(state, action)
                old = self.get_q(state, action)
                target = reward + self.gamma * self.max_q(next_state)
                self.q[state][action] = old + self.alpha * (target - old)
                state = next_state

    def policy(self):
        """Greedy policy: list of (item_index, decision)."""
        state = self.env.initial_state()
        out = []
        while not self.env.terminal(state):
            action = self.choose_action(state)
            if action is None:
                break
            out.append((state[0], action[0]))
            state = self.env.result(state, action)
        return out


if __name__ == "__main__":
    items = [(5, 12), (3, 4), (8, 20), (2, 1), (6, 9)]
    env = ShoppingEnvironment(items, budget=15)
    agent = QLearningAgent(env)
    agent.train(3000)
    print("Learned policy:", agent.policy())
    print("Q-table size:", len(agent.q))
