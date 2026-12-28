def dfs(isConnected, visited, city):
    visited[city] = True

    for neighbor in range(len(isConnected)):

        if isConnected[city][neighbor] == 1:
            if not visited[neighbor]:
                dfs(isConnected, visited, neighbor)


def find_circle_num(isConnected):
    n = len(isConnected)

    visited = [False] * n
    provinces = 0

    for city in range(n):

        if not visited[city]:
            provinces += 1
            dfs(isConnected, visited, city)

    return provinces


isConnected = [
    [1, 1, 0, 0],
    [1, 1, 0, 0],
    [0, 0, 1, 1],
    [0, 0, 1, 1]
]

print("Number of provinces:", find_circle_num(isConnected))