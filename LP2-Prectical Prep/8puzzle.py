import heapq

def solve_8_puzzle(start):
    goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
    # Manhattan distance heuristic
    def h(state):
        res = 0
        for i, val in enumerate(state):
            if val != 0:
                g_idx = goal.index(val)
                res += abs(i // 3 - g_idx // 3) + abs(i % 3 - g_idx % 3)
        return res

    # Priority Queue: (f_score, g_score, current_state, path)
    queue = [(h(start), 0, start, [])]
    visited = {start}

    while queue:
        f, g, curr, path = heapq.heappop(queue)
        if curr == goal: return path + [curr]

        z = curr.index(0)  # Find the empty tile
        # Potential moves: Up, Down, Left, Right
        for move in (z - 3, z + 3, z - 1, z + 1):
            if 0 <= move < 9 and abs(z % 3 - move % 3) + abs(z // 3 - move // 3) == 1:
                new_state = list(curr)
                new_state[z], new_state[move] = new_state[move], new_state[z]
                t_state = tuple(new_state)
                if t_state not in visited:
                    visited.add(t_state)
                    heapq.heappush(queue, (g + 1 + h(t_state), g + 1, t_state, path + [curr]))

# Example usage:
start_board = (1, 2, 3, 4, 0, 5, 7, 8, 6)
for step in solve_8_puzzle(start_board):
    print("",step[0:3], "\n", step[3:6], "\n", step[6:9], "\n---")