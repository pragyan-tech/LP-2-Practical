graph = {
"A" : ["B","C"],
"B" : ["D","E"],
"C" : ["F"],
"D" :[],
"E" :[],
"F" :[],
}
stack =[]
visited=set()

def DFS(node):
    visited.add(node)
    stack.append(node)
    while stack : 
        s = stack.pop()
        print(s,end=" ")
        for x in reversed(graph[s]):
            if x not in visited:
                visited.add(x)
                stack.append(x)    
DFS('A')
print("\n")
visited_n=set()
def dfs(node):
    if node not in visited_n:
        print(node, end=" ")
        visited_n.add(node)
        for neighbor in graph[node]:
            dfs(neighbor)
dfs('A')