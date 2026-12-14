graph = {"A": ["B", "C"], "B": ["D", "E"],
         "C": ["G"], "D": ["F"], "E": ["A"],
         "F": ["G"], "G": []}

def dfs(start, goal):
    todo = [start]
    # The parent map also records which locations we have discovered.
    parent = {start: None}
    order = []
    while todo:
        u = todo.pop()
        order.append(u)
        if u == goal:
            # Follow parent links from the lab back to the gate.
            path = []
            while u is not None:
                path.append(u)
                u = parent[u]
            return order, path[::-1]
        # Push C before B so that B is popped first.
        edges = reversed(graph[u])
        for v in edges:
            if v not in parent:
                parent[v] = u
                todo.append(v)
    return order, []

if __name__ == "__main__":
    order, path = dfs("A", "G")
    print("DFS", *order)
    print("Path", *path)
