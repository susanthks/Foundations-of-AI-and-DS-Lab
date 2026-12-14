from collections import deque

graph = {"A": ["B", "C"], "B": ["D", "E"],
         "C": ["G"], "D": ["F"], "E": ["A"],
         "F": ["G"], "G": []}

def bfs(start, goal):
    todo = deque([start])
    # The parent map also records which locations we have discovered.
    parent = {start: None}
    order = []
    while todo:
        u = todo.popleft()
        order.append(u)
        if u == goal:
            # Follow parent links from the lab back to the gate.
            path = []
            while u is not None:
                path.append(u)
                u = parent[u]
            return order, path[::-1]
        edges = graph[u]
        for v in edges:
            if v not in parent:
                parent[v] = u
                todo.append(v)
    return order, []

if __name__ == "__main__":
    order, path = bfs("A", "G")
    print("BFS", *order)
    print("Path", *path)
