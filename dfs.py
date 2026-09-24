def dfs(start, adj, vis):
    vis[start] = True
    print(start, end=" ")

    for neigh in adj[start]:
        if not vis[neigh]:
            dfs(neigh, adj, vis)
            
adj = [
    [1,4],
    [3,4],
    [5,6],
    [2,3],
    [3,5],
    [],
    []
]

vis = [False] * len(adj)
print("DFS Traversal")
dfs(0, adj, vis)
