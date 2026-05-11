graph = {
    'A': {'B': 1, 'C': 3},
    'B': {'A':1,'C': 5, 'D': 4,'E': 2},
    'C': {'A':3,'B': 5, 'E': 2},
    'D': {'B':4,'H': 3, 'E': 1},
    'E': {'C':2,'B': 2, 'D': 1,'H': 7},
    'H': {'D': 3, 'E': 7},
}

visited=['A']
cost=0
while len(visited)<len(graph):
    min_edge=9999
    for i in visited:
        for j in graph[i]:
            if j not in visited:
                if graph[i][j]<min_edge:
                    min_edge=graph[i][j]
                    x=i
                    y=j
    print(x, "->", y, "=", min_edge)
    cost += min_edge
    visited.append(y)

print("total cost is : ",cost)
print("\n")

graph = {
    'A': {'B': 1, 'C': 3},
    'B': {'A':1,'C': 5, 'D': 4,'E': 2},
    'C': {'A':3,'B': 5, 'E': 2},
    'D': {'B':4,'H': 3, 'E': 1},
    'E': {'C':2,'B': 2, 'D': 1,'H': 7},
    'H': {'D': 3, 'E': 7},
}
edges=[]
for i in graph:
    for j in graph[i]:
        if (graph[i][j],j,i) not in edges:
            edges.append((graph[i][j],i,j))
edges.sort()
parent={}
for node in graph:
    parent[node]=node

def find(x):
    while parent[x]!=x:
        x=parent[x]
    return x

def union(a,b):
    parent[find(a)]=find(b)

cost=0
for edge in edges:
    weight,u,v =edge
    if find(u)!=find(v):
        print(u,"->",v,"=",weight)
        cost+=weight
        union(u,v)
print("Total cost is : ",cost)