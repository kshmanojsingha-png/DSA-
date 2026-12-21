import heapq

def dijkstra(graph, start):

    distances = {
        node: float("inf")
        for node in graph
    }

    distances[start] = 0

    min_heap = [(0, start)]

    while min_heap:

        current_distance, current_node = heapq.heappop(min_heap)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node]:

            distance = current_distance + weight

            if distance < distances[neighbor]:

                distances[neighbor] = distance

                heapq.heappush(
                    min_heap,
                    (distance, neighbor)
                )

    return distances

graph = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: []
}

result = dijkstra(graph, 0)

print(result)