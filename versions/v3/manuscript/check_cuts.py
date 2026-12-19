"""Check interface matchings against vertex deletion in finite examples."""

from itertools import combinations, product


def make_graph(sizes, clique_layers, layer_pairs):
    layers = []
    index = 0
    for size in sizes:
        layers.append(tuple(range(index, index + size)))
        index += size
    cliques = [sum((layers[layer] for layer in block), ()) for block in clique_layers]
    edges = {edge for clique in cliques for edge in combinations(clique, 2)}
    possibilities = [tuple(product(layers[left], layers[right])) for left, right in layer_pairs]
    return index, edges, possibilities


def connected(graph, remaining):
    unseen = set(remaining)
    frontier = [unseen.pop()]
    while frontier:
        neighbors = graph[frontier.pop()] & unseen
        unseen -= neighbors
        frontier.extend(neighbors)
    return not unseen


def minimum_cuts(order, edges):
    graph = [set() for vertex in range(order)]
    for left, right in edges:
        graph[left].add(right)
        graph[right].add(left)
    vertices = set(range(order))
    for size in range(1, order - 1):
        cuts = {frozenset(removed) for removed in combinations(vertices, size)
                if not connected(graph, vertices.difference(removed))}
        if cuts:
            return size, cuts
    raise AssertionError('Expected a noncomplete graph')


def matching_size(edges):
    for size in range(min(len({left for left, right in edges}),
                          len({right for left, right in edges})), 0, -1):
        if any(len(set(sum(matching, ()))) == 2 * size for matching in combinations(edges, size)):
            return size
    raise AssertionError('Expected a nonempty interface')


def check(order, clique_edges, interfaces):
    edges = clique_edges.union(*interfaces)
    expected = min(map(matching_size, interfaces))
    size, actual_cuts = minimum_cuts(order, edges)
    predicted_cuts = set()
    for interface in interfaces:
        endpoints = set(sum(interface, ()))
        for removed in combinations(endpoints, expected):
            if all(left in removed or right in removed for left, right in interface):
                predicted_cuts.add(frozenset(removed))
    if size != expected or actual_cuts != predicted_cuts:
        raise AssertionError((order, interfaces, size, expected, actual_cuts, predicted_cuts))
    return size


def nonempty_subsets(items):
    for size in range(1, len(items) + 1):
        yield from combinations(items, size)


def main():
    order, edges, (possibilities,) = make_graph((3, 1, 1, 3, 1), ((0, 1, 2), (3, 4)), ((0, 3),))
    count = 0
    for interface in nonempty_subsets(possibilities):
        check(order, edges, (interface,))
        count += 1
    print(f'One interface with 3 vertices per side: {count} edge sets')

    for blocks, pairs in (
        (((0, 1, 2), (3, 4), (5, 6)), ((0, 3), (4, 5))),
        (((0, 1, 2), (3, 4), (5, 6)), ((0, 3), (1, 6))),
    ):
        sizes = tuple(2 if any(layer in pair for pair in pairs) else 1 for layer in range(7))
        order, edges, possibilities = make_graph(sizes, blocks, pairs)
        count = 0
        for interfaces in product(*(nonempty_subsets(interface) for interface in possibilities)):
            check(order, edges, interfaces)
            count += 1
        print(f'Two interfaces with 2 vertices per side, layer pairs {pairs}: {count} edge sets')

    count = 0
    for blocks in range(1, 4):
        for size in range(1, 4):
            for surplus in range(2 * blocks):
                sizes = (size, 1 + surplus, 1) + (size,) * (2 * blocks - 1) + (1,)
                cliques = ((0, 1, 2),) + tuple((3 + 2 * step, 4 + 2 * step) for step in range(blocks))
                pairs = ((0, 3),) + tuple((2 + 2 * step, 3 + 2 * step) for step in range(1, blocks))
                order, edges, possibilities = make_graph(sizes, cliques, pairs)
                interfaces = tuple(tuple(interface[offset * (size + 1)] for offset in range(size))
                                   for interface in possibilities)
                actual = check(order, edges, interfaces)
                if actual != (order - 3) // (2 * blocks):
                    raise AssertionError((order, blocks, actual))
                count += 1
    print(f'Sharp order examples: {count} graphs, 1–3 blocks and vertex connectivity 1–3')


if __name__ == '__main__':
    main()
