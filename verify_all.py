"""Run a smoke test for every CS50AI project and report pass/fail."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
AI = os.path.join(ROOT, "CS50AI")

TESTS = [
    ("P0 Degrees", "project0-degrees", ["python3", "degrees.py", ".", "1", "6"]),
    ("P0 Tic-Tac-Toe", "project0-tictactoe", ["python3", "-c", "import tictactoe as t; assert t.minimax(t.initial_state()) is not None"]),
    ("P1 Knights", "project1-knights", ["python3", "-c", "from knights import solve; print(solve([('A','A',True),('B','A',True)]))"]),
    ("P1 Minesweeper", "project1-minesweeper", ["python3", "-c", "from minesweeper import Minesweeper; m=Minesweeper(4,4,{(2,2),(3,3)}); m.solve((0,0)); assert len(m.revealed)>1"]),
    ("P2 PageRank", "project2-pagerank", ["python3", "pagerank.py"]),
    ("P2 Heredity", "project2-heredity", ["python3", "heredity.py"]),
    ("P3 Crossword", "project3-crossword", ["python3", "generate.py", "structure.txt", "words.txt"]),
    ("P4 Shopping", "project4-shopping", ["python3", "-c", "import shopping; e=shopping.ShoppingEnvironment([(5,12),(3,4)],15); a=shopping.QLearningAgent(e); a.train(200); print(a.policy())"]),
    ("P4 Nim", "project4-nim", ["python3", "-c", "import nim; a=nim.train((3,4),500); print(nim.play_against_optimal(a,(3,4)) is not None)"]),
    ("P5 Traffic", "project5-traffic", ["python3", "traffic.py"]),
    ("P6 Parser", "project6-parser", ["bash", "-c", "echo 'the dog chases the cat' | python3 parser.py rules.txt"]),
    ("P6 Attention", "project6-attention", ["python3", "attention.py"]),
]


def main():
    passed = 0
    for name, folder, cmd in TESTS:
        cwd = os.path.join(AI, folder)
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=180)
        ok = r.returncode == 0
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
        if not ok:
            print("  stdout:", r.stdout.strip()[:300])
            print("  stderr:", r.stderr.strip()[:300])
    print(f"\n{passed}/{len(TESTS)} passed")


if __name__ == "__main__":
    main()
