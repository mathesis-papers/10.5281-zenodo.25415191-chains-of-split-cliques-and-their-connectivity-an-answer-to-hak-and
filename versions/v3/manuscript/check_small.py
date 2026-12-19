"""Compare the numerical equality and the layer construction up to order six."""

from itertools import combinations, product


def from_layers(order, edges):
    complete = (1 << len(edges)) - 1
    graphs = {complete} if order >= 3 else set()
    if order < 5:
        return graphs
    for labels in product(range(5), repeat=order):
        if len(set(labels)) != 5:
            continue
        if labels.index(1) > labels.index(2):
            continue
        block_edges = 0
        possible = []
        for position, (left, right) in enumerate(edges):
            pair = {labels[left], labels[right]}
            if pair <= {0, 1, 2} or pair <= {3, 4}:
                block_edges |= 1 << position
            elif pair == {0, 3}:
                possible.append(1 << position)
        submasks = [0]
        for edge in possible:
            submasks += [mask | edge for mask in submasks]
        graphs.update(block_edges | mask for mask in submasks[1:])
    return graphs


def equality_graphs(order, edges):
    connected = 0
    qualifying = set()
    subsets = []
    for count in range(1, order + 1):
        for vertices in combinations(range(order), count):
            internal = sum(1 << bit for bit, (left, right) in enumerate(edges)
                           if left in vertices and right in vertices)
            subsets.append((count, internal))
    for mask in range(1 << len(edges)):
        distance = [[0 if left == right else order for right in range(order)]
                    for left in range(order)]
        for bit, (left, right) in enumerate(edges):
            if mask >> bit & 1:
                distance[left][right] = distance[right][left] = 1
        for via in range(order):
            for left in range(order):
                for right in range(left + 1, order):
                    length = distance[left][via] + distance[via][right]
                    if length < distance[left][right]:
                        distance[left][right] = distance[right][left] = length
        if order in distance[0]:
            continue
        connected += 1
        triameter = max(distance[left][middle] + distance[left][right]
                        + distance[middle][right]
                        for left, middle, right in product(range(order), repeat=3))
        alpha = max(count for count, internal in subsets if not (internal & mask))
        if triameter == 4 * alpha - 1:
            qualifying.add(mask)
    return connected, qualifying


def main():
    print('Order | connected labelled graphs | tr = 4 alpha - 1 | layer construction')
    for order in range(1, 7):
        edges = tuple(combinations(range(order), 2))
        connected, qualifying = equality_graphs(order, edges)
        constructed = from_layers(order, edges)
        if qualifying != constructed:
            raise SystemExit(f'Mismatch at order {order}: {qualifying ^ constructed}')
        print(f'{order:5} | {connected:25} | {len(qualifying):16} | {len(constructed):18}')


if __name__ == '__main__':
    main()
