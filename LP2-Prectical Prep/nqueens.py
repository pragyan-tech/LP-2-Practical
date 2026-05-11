def solve_backtracking(n, r=0, queens=[]):
    if r == n: return queens  # Success! All rows filled.

    for c in range(n):
        # Check if the column 'c' is safe from queens in previous rows
        if all(abs(c - qc) not in (0, r - qr) for qr, qc in enumerate(queens)):
            # Recurse to the next row
            result = solve_backtracking(n, r + 1, queens + [c])
            if result: return result
    return None

# Convert result to Matrix
solution = solve_backtracking(5)
print("--- Backtracking Matrix ---")
for col in solution:
    print([1 if i == col else 0 for i in range(4)])

import heapq

def solve_branch_and_bound(n):
    # Queue stores: (priority, queens_tuple)
    # Priority = n - number_of_queens (lower number means closer to goal)
    queue = [(n, ())]
    
    while queue:
        _, queens = heapq.heappop(queue)
        r = len(queens)
        
        if r == n: return queens # Goal reached

        for c in range(n):
            # Check constraints (The 'Bound')
            if all(abs(c - qc) not in (0, r - i) for i, qc in enumerate(queens)):
                # Push the new state into the priority queue
                new_state = queens + (c,)
                heapq.heappush(queue, (n - len(new_state), new_state))

# Convert result to Matrix
solution_bb = solve_branch_and_bound(4)
print("\n--- Branch and Bound Matrix ---")
for col in solution_bb:
    print([1 if i == col else 0 for i in range(4)])