graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'C': 2, 'D': 5},
    'C': {'D': 1},
    'D': {}
}

dist = {}

for node in graph:
    dist[node] = 999

dist['A'] = 0

visited = []

while len(visited) < len(graph):
    min_node = None

    for node in graph:
        if node not in visited:
            if min_node is None or dist[node] < dist[min_node]:
                min_node = node

    visited.append(min_node)

    for neighbor in graph[min_node]:
        new_dist = dist[min_node] + graph[min_node][neighbor]

        if new_dist < dist[neighbor]:
            dist[neighbor] = new_dist

print(dist)
# Job Scheduling Algorithm (Simple Version)

print("\n")
jobs = [
    ('J1', 2, 100),   # (Job ID, Deadline, Profit)
    ('J2', 1, 50),
    ('J3', 3, 10),
    ('J4', 1, 20)
]

# Sort jobs by profit in descending order
jobs.sort(key=lambda x: x[2], reverse=True)

max_deadline = 0

for job in jobs:
    if job[1] > max_deadline:
        max_deadline = job[1]

# Empty slots
slots = [False] * max_deadline
result = [''] * max_deadline

total_profit = 0

for job in jobs:

    job_id = job[0]
    deadline = job[1]
    profit = job[2]

    # Check slots from deadline-1 to 0
    for i in range(deadline - 1, -1, -1):

        if slots[i] == False:

            slots[i] = True
            result[i] = job_id
            total_profit += profit
            break

print("Selected Jobs:")

for job in result:
    print(job)

print("Total Profit:", total_profit)