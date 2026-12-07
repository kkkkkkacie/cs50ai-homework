"""CS50AI Project 2 — Uncertainty — PageRank

Compute page importance from a web graph by (a) random sampling and
(b) iterative update until convergence.

Corpus format: dict[str, set[str]] mapping a page to pages it links to.
"""

import random


def transition_model(corpus, page, damping_factor):
    """Return probability distribution over all pages after one link follow."""
    pages = set(corpus)
    dist = {p: 0.0 for p in pages}
    links = corpus[page]

    if not links:
        # dangling node: link uniformly to all pages
        for p in pages:
            dist[p] = 1.0 / len(pages)
    else:
        for p in pages:
            dist[p] = (1 - damping_factor) / len(pages)
        for linked in links:
            dist[linked] += damping_factor / len(links)
    return dist


def sample_pagerank(corpus, damping_factor, n):
    """Estimate PageRank by n random surfer samples."""
    pages = list(corpus)
    counts = {p: 0 for p in pages}
    page = random.choice(pages)
    for _ in range(n):
        counts[page] += 1
        dist = transition_model(corpus, page, damping_factor)
        r = random.random()
        acc = 0.0
        for p in pages:
            acc += dist[p]
            if r <= acc:
                page = p
                break
    return {p: counts[p] / n for p in pages}


def iterate_pagerank(corpus, damping_factor, epsilon=0.001):
    """Compute PageRank iteratively until max change < epsilon."""
    pages = set(corpus)
    n = len(pages)
    ranks = {p: 1.0 / n for p in pages}

    # Incoming links: for each page, pages that link to it (dangling -> all)
    incoming = {p: set() for p in pages}
    for src, links in corpus.items():
        targets = links if links else pages
        for dst in targets:
            incoming[dst].add(src)

    while True:
        new = {}
        for p in pages:
            total = 0.0
            for src in incoming[p]:
                src_links = corpus[src]
                num = len(src_links) if src_links else n
                total += ranks[src] / num
            new[p] = (1 - damping_factor) / n + damping_factor * total
        delta = max(abs(new[p] - ranks[p]) for p in pages)
        ranks = new
        if delta < epsilon:
            break
    # normalize (small drift from dangling node handling)
    s = sum(ranks.values())
    return {p: ranks[p] / s for p in pages}


SAMPLE_CORPUS = {
    "1.html": {"2.html", "3.html"},
    "2.html": {"3.html"},
    "3.html": {"2.html"},
    "4.html": set(),          # dangling page
}


if __name__ == "__main__":
    print("Sample PageRank (iterate):")
    for p, r in sorted(iterate_pagerank(SAMPLE_CORPUS, 0.85).items()):
        print(f"  {p}: {r:.4f}")
    print("Sample PageRank (10k samples):")
    for p, r in sorted(sample_pagerank(SAMPLE_CORPUS, 0.85, 10000).items()):
        print(f"  {p}: {r:.4f}")
