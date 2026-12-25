def kruskal(vertices, edges):

    parent = list(range(vertices))
    rank = [0] * vertices

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(a, b):
        root_a = find(a)
        root_b = find(b)

        if root_a == root_b:
            return False

        if rank[root_a] < rank[root_b]:
            parent[root_a] = root_b
        elif rank[root_a] > rank[root_b]:
            parent[root_b] = root_a
        else:
            parent[root_b] = root_a
            rank[root_a] += 1

        return True

    edges = sorted(edges)

    mst = []
    total_weight = 0

    for weight, u, v in edges:
        if union(u, v):
            mst.append((u, v, weight))
            total_weight += weight

            if len(mst) == vertices - 1:
                break

    if len(mst) != vertices - 1:
        return None

    return mst, total_weight

vertices = 4

edges = [
    (4, 0, 1),
    (3, 0, 2),
    (1, 1, 2),
    (2, 1, 3),
    (4, 2, 3)
]

result = kruskal(vertices, edges)

if result is None:
    print("The graph is disconnected.")
else:
    mst, total = result
    print("MST Edges:", mst)
    print("Total MST Weight:", total)