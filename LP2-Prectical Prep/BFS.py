graph = {
    'A' : ['B','C'],
    'B' : ['D','E'],
    'C' : ['F'],
    'D' : [],
    'E' : [],
    'F' : []
}
visited = set()
queue = []

def bfs(node) : 
    visited.add(node)
    queue.append(node)
    while queue:
        s = queue.pop(0)
        print(s,end= " ")
        for neighbours in graph[s]:
            if neighbours not in visited: 
                visited.add(neighbours)
                queue.append(neighbours)

bfs('A')

