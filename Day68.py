def bellman_ford(vertices, edges, start):

    distances = [float("inf")] * vertices

    distances[start] = 0

    for i in range(vertices - 1):

        updated = False

        for u, v, weight in edges:

            if distances[u] != float("inf"):

                new_distance = distances[u] + weight

                if new_distance < distances[v]:

                    distances[v] = new_distance
                    updated = True

        if not updated:
            break

    for u, v, weight in edges:

        if distances[u] != float("inf"):

            if distances[u] + weight < distances[v]:
                return None

    return distances

vertices = 5

edges = [
    (0, 1, 4),
    (0, 2, 5),
    (1, 2, -2),
    (2, 3, 3),
    (3, 4, 2),
    (1, 3, 4)
]

result = bellman_ford(vertices, edges, 0)

if result is None:
    print("Negative-weight cycle detected")
else:
    print(result)