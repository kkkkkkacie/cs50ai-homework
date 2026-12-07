"""CS50AI Project 0 — Search — Degrees

Given two actor/actress IDs, find the shortest chain of co-starring movies
connecting them (six degrees of separation). Uses breadth-first search over a
bipartite graph of people and movies stored in a SQLite database.

Usage:
    python3 degrees.py <directory-with-large.db>        # interactive
    python3 degrees.py <dir> <source_id> <target_id>    # direct
"""

import csv
import os
import sqlite3
import sys
from collections import deque


class Graph:
    def __init__(self, directory):
        db = os.path.join(directory, "large.db")
        if not os.path.exists(db):
            db = os.path.join(directory, "small.db")
        if not os.path.exists(db):
            raise SystemExit(f"No database found in {directory}")

        self.conn = sqlite3.connect(db)
        self.conn.row_factory = sqlite3.Row
        self.names = {}
        for row in self.conn.execute("SELECT id, name FROM people"):
            self.names[row["id"]] = row["name"]

    def neighbors(self, person_id):
        """Return (neighbor_person_id, movie_title) for every co-star."""
        cur = self.conn.execute(
            """
            SELECT s2.person_id AS other, m.title AS title
            FROM stars s1
            JOIN stars s2 ON s1.movie_id = s2.movie_id AND s2.person_id != s1.person_id
            JOIN movies m ON m.id = s1.movie_id
            WHERE s1.person_id = ?
            """,
            (person_id,),
        )
        return [(r["other"], r["title"]) for r in cur]

    def person_id(self, name):
        for pid, n in self.names.items():
            if n.lower() == name.lower():
                return pid
        return None


def shortest_path(graph, source, target):
    """BFS. Return (path_of_person_ids, path_of_movie_titles) or (None, None)."""
    if source == target:
        return [source], []

    # parent[person] = (previous_person, movie_title_used_to_get_here)
    parent = {source: (None, None)}
    queue = deque([source])

    while queue:
        person = queue.popleft()
        for neighbor, movie in graph.neighbors(person):
            if neighbor in parent:
                continue
            parent[neighbor] = (person, movie)
            if neighbor == target:
                # Reconstruct
                people, movies = [], []
                cur = target
                while cur is not None:
                    people.append(cur)
                    prev, mv = parent[cur]
                    if mv is not None:
                        movies.append(mv)
                    cur = prev
                return list(reversed(people)), list(reversed(movies))
            queue.append(neighbor)
    return None, None


def main():
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python3 degrees.py <directory> [source_id target_id]")
    graph = Graph(sys.argv[1])

    if len(sys.argv) == 4:
        source, target = int(sys.argv[2]), int(sys.argv[3])
    else:
        source = prompt_for_person(graph, "Source")
        target = prompt_for_person(graph, "Target")

    people, movies = shortest_path(graph, source, target)
    if people is None:
        print("No connection found.")
        return

    print(f"{len(movies)} degrees of separation.")
    for i, person_id in enumerate(people):
        print(f"{i}: {graph.names[person_id]}")
        if i < len(movies):
            print(f"   appeared in {movies[i]}")


def prompt_for_person(graph, role):
    print(f"{role} person:")
    name = input("  Name: ").strip()
    pid = graph.person_id(name)
    while pid is None:
        print("  No person with that name. Try again.")
        name = input("  Name: ").strip()
        pid = graph.person_id(name)
    print(f"  {name} has ID {pid}")
    return pid


if __name__ == "__main__":
    main()
