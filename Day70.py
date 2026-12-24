import heapq

def prims_algorithm(graph, start=0):

    visited = set()

    min_heap = [(0, start)]

    total_weight = 0
    mst_edges = []

    while min_heap and len(visited) < len(graph):

        weight, node = heapq.heappop(min_heap)

        if node in visited:
            continue

        visited.add(node)

        total_weight += weight

        if weight != 0:
            mst_edges.append((node, weight))

        for neighbor, edge_weight in graph[node]:

            if neighbor not in visited:
                heapq.heappush(
                    min_heap,
                    (edge_weight, neighbor)
                )

    if len(visited) != len(graph):
        return None

    return total_weight, mst_edges


graph = {
    0: [(1, 2), (2, 3)],
    1: [(0, 2), (2, 4), (3, 3)],
    2: [(0, 3), (1, 4), (3, 5), (4, 6)],
    3: [(1, 3), (2, 5), (4, 2)],
    4: [(2, 6), (3, 2)]
}

result = prims_algorithm(graph)

if result is None:
    print("Graph is disconnected")
else:
    total_weight, mst_edges = result

    print("MST edges:", mst_edges)
    print("Total weight:", total_weight)