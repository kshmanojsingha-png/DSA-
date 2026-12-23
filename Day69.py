def floyd_warshall(graph):

    n = len(graph)

    dist = [row[:] for row in graph]

    for k in range(n):

        for i in range(n):

            for j in range(n):

                if dist[i][k] != float("inf") and dist[k][j] != float("inf"):

                    new_distance = dist[i][k] + dist[k][j]

                    if new_distance < dist[i][j]:
                        dist[i][j] = new_distance

    return dist

INF = float("inf")

graph = [
    [0,   5,   10],
    [INF, 0,   3],
    [INF, INF, 0]
]

result = floyd_warshall(graph)

for row in result:
    print(row)