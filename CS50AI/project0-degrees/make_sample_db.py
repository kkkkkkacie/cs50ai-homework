"""Generate a tiny sample SQLite database for degrees.py demo."""
import os
import sqlite3

PEOPLE = [
    (1, "Kevin Bacon"), (2, "Tom Hanks"), (3, "Meg Ryan"),
    (4, "Denzel Washington"), (5, "Julia Roberts"), (6, "Brad Pitt"),
    (7, "Unknown Actor"),
]
MOVIES = [
    (10, "Apollo 13"), (11, "You've Got Mail"), (12, "The Pelican Brief"),
    (13, "Ocean's Eleven"), (14, "Philadelphia"),
]
STARS = [
    (1, 10), (2, 10),          # Bacon - Hanks: Apollo 13
    (2, 11), (3, 11),          # Hanks - Ryan: You've Got Mail
    (3, 12), (4, 12),          # Ryan - Washington: The Pelican Brief
    (4, 13), (6, 13),          # Washington - Pitt: Ocean's Eleven
    (2, 14), (5, 14),          # Hanks - Roberts: Philadelphia
]


def main():
    os.makedirs(os.path.dirname(__file__), exist_ok=True)
    path = os.path.join(os.path.dirname(__file__), "small.db")
    conn = sqlite3.connect(path)
    conn.execute("DROP TABLE IF EXISTS stars")
    conn.execute("DROP TABLE IF EXISTS movies")
    conn.execute("DROP TABLE IF EXISTS people")
    conn.execute("CREATE TABLE people (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
    conn.execute("CREATE TABLE movies (id INTEGER PRIMARY KEY, title TEXT NOT NULL)")
    conn.execute(
        "CREATE TABLE stars (movie_id INTEGER NOT NULL, person_id INTEGER NOT NULL, "
        "PRIMARY KEY (movie_id, person_id))"
    )
    conn.executemany("INSERT INTO people VALUES (?, ?)", PEOPLE)
    conn.executemany("INSERT INTO movies VALUES (?, ?)", MOVIES)
    # STARS 以 (person_id, movie_id) 书写，表结构为 (movie_id, person_id)
    conn.executemany("INSERT INTO stars VALUES (?, ?)", [(m, p) for p, m in STARS])
    conn.commit()
    conn.close()
    print(f"Created {path}")


if __name__ == "__main__":
    main()
