"""Compare exact rooted and total walk counts on small graphs and their covers."""

from collections import Counter
from itertools import combinations


def rooted_walks(order, edges, max_length):
    counts = [1] * order
    yield tuple(counts)
    for _ in range(max_length):
        next_counts = [0] * order
        for left, right in edges:
            next_counts[left] += counts[right]
            next_counts[right] += counts[left]
        counts = next_counts
        yield tuple(counts)


def main():
    graph_count = 0
    for order in range(6):
        possible_edges = tuple(combinations(range(order), 2))
        for mask in range(1 << len(possible_edges)):
            edges = tuple(edge for index, edge in enumerate(possible_edges) if (mask >> index) & 1)
            cover_edges = tuple(pair for left, right in edges for pair in ((left, order + right), (right, order + left)))
            base = list(rooted_walks(order, edges, 10))
            cover = list(rooted_walks(2 * order, cover_edges, 10))
            if cover != [counts + counts for counts in base]:
                raise ValueError(f"Rooted walk mismatch for order {order}, edge mask {mask}")
            if [sum(counts) for counts in cover] != [2 * sum(counts) for counts in base]:
                raise ValueError(f"Total walk mismatch for order {order}, edge mask {mask}")
            base_profiles = Counter(zip(*base))
            if Counter(zip(*cover)) != Counter({profile: 2 * count for profile, count in base_profiles.items()}):
                raise ValueError(f"Profile multiplicity mismatch for order {order}, edge mask {mask}")
            graph_count += 1
    print(f"For all {graph_count} labelled simple graphs on 0–5 vertices and lengths 0–10, "
          "the cover duplicates the rooted counts and doubles the total counts and profile multiplicities.")


if __name__ == "__main__":
    main()
