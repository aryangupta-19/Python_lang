from collections import deque

def bfs(start, adj):
    visited = [False] * len(adj)
    q = deque()

    visited[start] = True
    q.append(start)

    while q: 
        node = q.popleft()
        print(node, end=" ")

        for neigh in adj[node]:
            if not visited[neigh]:
                visited[neigh] = True
                q.append(neigh)

#Graph
adj = [
    [1,4],
    [3,4],
    [5,6],
    [2,3],
    [3,5],
    [],
    []
]

print("BFS Traversal")
bfs(0, adj)
