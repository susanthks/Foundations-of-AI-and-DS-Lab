from collections import deque

graph = {"A": ["B", "C"], "B": ["D", "E"],
         "C": ["G"], "D": ["F"], "E": ["A"],
         "F": ["G"], "G": []}

def search(start, goal, bfs):
    todo = deque([start])
    parent = {start: None}
    order = []
    while todo:
        u = todo.popleft() if bfs else todo.pop()
        order.append(u)
        if u == goal:
            path = []
            while u is not None:
                path.append(u)
                u = parent[u]
            return order, path[::-1]
        edges = graph[u] if bfs else reversed(graph[u])
        for v in edges:
            if v not in parent:
                parent[v] = u
                todo.append(v)
    return order, []

for mode in [True, False]:
    order, path = search("A", "G", mode)
    print("BFS" if mode else "DFS", *order)
    print("Path", *path)
