from collections import defaultdict
from functools import partial
from itertools import pairwise, starmap


def sum_middle_number(edges: list[list[int]], queues: list[list[int]]) -> int:
    possibles_queues = filter(partial(is_topologically_sorted, edges), queues)

    return sum(map(lambda queue: queue[len(queue) // 2], possibles_queues))


def get_filtered_edges(edges: list[list[int]], queue: list[int]) -> list[list[int]]:
    filtered_edges = filter(lambda edge: edge[0] in queue and edge[1] in queue, edges)

    return filtered_edges


def is_topologically_sorted(edges: list[list[int]], queue: list[int]) -> bool:
    filtered_edges = get_filtered_edges(edges, queue)
    topological_level = get_topological_levels(filtered_edges)

    return all(starmap(lambda x, y: topological_level[x] < topological_level[y], pairwise(queue)))


def build_topological_graph(edges: list[list[int]]) -> dict[int, list[int]]:
    graph = defaultdict(list)
    for pre, post in edges:
        graph[pre].append(post)

    return graph


def get_in_degrees(graph: dict[int, list[int]]) -> dict[int, int]:
    in_degrees = defaultdict(int)

    for node in graph:
        for neighbor in graph[node]:
            in_degrees[neighbor] += 1

    return in_degrees


def get_topological_levels(edges: list[list[int]]) -> dict[int, int]:
    graph = build_topological_graph(edges)
    in_degrees = get_in_degrees(graph)

    zero_in_degrees = list(filter(lambda node: in_degrees[node] == 0, graph))

    topological_levels, curr_level = defaultdict(int), 0
    while zero_in_degrees:
        new_zero_in_degrees = []
        for node in zero_in_degrees:
            topological_levels[node] = curr_level
            for neighbor in graph[node]:
                in_degrees[neighbor] -= 1
                if in_degrees[neighbor] == 0:
                    new_zero_in_degrees.append(neighbor)
        curr_level += 1
        zero_in_degrees = new_zero_in_degrees

    return topological_levels


def sum_middle_number_incorrect(edges: list[list[int]], queues: list[list[int]]) -> int:
    count = 0
    for queue in queues:
        filtered_edges = get_filtered_edges(edges, queue)
        topological_level = get_topological_levels(filtered_edges)
        if all(starmap(lambda x, y: topological_level[x] < topological_level[y], pairwise(queue))):
            continue
        sorted_queue = sorted(queue, key=lambda x: topological_level[x])
        count += sorted_queue[len(queue) // 2]

    return count


def main():
    with open('input.txt') as input_file:
        lines = list(map(str.strip, input_file.readlines()))
    ordering, updates = [], []

    for line in lines:
        if '|' in line:
            ordering.append(list(map(int, line.split('|'))))
        elif ',' in line:
            updates.append(list(map(int, line.split(','))))

    print(f"Part 1: {sum_middle_number(edges=ordering, queues=updates)}")
    print(f"Part 2: {sum_middle_number_incorrect(edges=ordering, queues=updates)}")


if __name__ == "__main__":
    main()
