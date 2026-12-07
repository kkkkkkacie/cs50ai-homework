"""CS50AI Project 2 — Uncertainty — Heredity

Bayesian network for gene inheritance and trait expression.
Given evidence (who has the trait), compute posterior probabilities of each
person's gene count (0/1/2) and whether they have the trait.
"""

from itertools import product

PROBS = {
    "gene": {0: 0.96, 1: 0.03, 2: 0.01},
    "trait": {
        0: {True: 0.01, False: 0.99},
        1: {True: 0.50, False: 0.50},
        2: {True: 0.99, False: 0.01},
    },
    "mutation": 0.01,
}


def gene_probability(person, genes, all_genes):
    """P(person has `genes` copies | parents' gene counts)."""
    parents = person.get("parents", [])
    if not parents:
        return PROBS["gene"][genes]

    # probability each parent passes a copy of the gene
    pass_probs = []
    for parent in parents:
        n = all_genes[parent]
        if n == 0:
            p = PROBS["mutation"]
        elif n == 1:
            p = 0.5
        else:
            p = 1 - PROBS["mutation"]
        pass_probs.append(p)

    a, b = pass_probs[0], pass_probs[1] if len(pass_probs) > 1 else 0.0
    if len(pass_probs) == 1:
        return {0: 1 - a, 1: a, 2: 0}[genes]
    return {
        0: (1 - a) * (1 - b),
        1: a * (1 - b) + (1 - a) * b,
        2: a * b,
    }[genes]


def joint_probability(people, one_gene, two_genes, have_trait):
    """Probability of a complete assignment of genes and traits."""
    genes = {}
    for p in people:
        genes[p] = 2 if p in two_genes else 1 if p in one_gene else 0

    prob = 1.0
    for person, info in people.items():
        g = genes[person]
        prob *= gene_probability(info, g, genes)
        prob *= PROBS["trait"][g][person in have_trait]
    return prob


def update(probabilities, one_gene, two_genes, have_trait, value):
    """Add `value` to the joint distribution entry for this assignment."""
    for person in probabilities:
        genes = 2 if person in two_genes else 1 if person in one_gene else 0
        trait = person in have_trait
        probabilities[person]["gene"][genes] += value
        probabilities[person]["trait"][trait] += value


def normalize(probabilities):
    for person in probabilities:
        for var in ("gene", "trait"):
            total = sum(probabilities[person][var].values())
            for key in probabilities[person][var]:
                probabilities[person][var][key] /= total


def inference(evidence, prior):
    """Return posterior distribution given evidence = {person: {"trait": bool}}."""
    people = {
        name: {"name": name, "parents": info.get("parents", [])}
        for name, info in prior.items()
    }
    probabilities = {
        name: {"gene": {0: 0.0, 1: 0.0, 2: 0.0}, "trait": {True: 0.0, False: 0.0}}
        for name in people
    }

    names = list(people)
    for gene_state in product([0, 1, 2], repeat=len(names)):
        assignment = dict(zip(names, gene_state))
        one = {n for n in names if assignment[n] == 1}
        two = {n for n in names if assignment[n] == 2}
        for trait_state in product([True, False], repeat=len(names)):
            trait = {n for n in names if trait_state[names.index(n)]}
            # skip assignments inconsistent with evidence
            if any((p in trait) != e["trait"] for p, e in evidence.items()):
                continue
            p = joint_probability(people, one, two, trait)
            update(probabilities, one, two, trait, p)

    normalize(probabilities)
    return probabilities


EXAMPLE = {
    "Harry": {"name": "Harry", "parents": ["James", "Lily"]},
    "James": {"name": "James", "parents": []},
    "Lily": {"name": "Lily", "parents": []},
}


if __name__ == "__main__":
    result = inference({"Harry": {"trait": True}}, EXAMPLE)
    for name, dist in result.items():
        print(name, "gene:", {k: round(v, 4) for k, v in dist["gene"].items()},
              "trait:", {k: round(v, 4) for k, v in dist["trait"].items()})
