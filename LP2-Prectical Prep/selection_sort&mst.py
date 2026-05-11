arr = [13,45,23,1,56,24]
n = len(arr)

for i in range(n):
    min_index = i
    for j in range(i+1,n):
        if arr[j]<arr[min_index]:
            min_index=j
    arr[i],arr[min_index]=arr[min_index],arr[i]
print (arr)

graph = {
    'A': {'B': 1, 'C': 3},
    'B': {'A':1,'C': 5, 'D': 4,'E': 2},
    'C': {'A':3,'B': 5, 'E': 1},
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
