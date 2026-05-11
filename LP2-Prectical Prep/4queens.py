import heapq

def solve_and_print_4_queens(n=4):
    queue = [(n, ())]
    while queue:
        h, queens = heapq.heappop(queue)
        if len(queens) == n:
            # Generate and print the matrix
            for col in queens:
                row = [0] * n
                row[col] = 1
                print(row)
            return

        row_idx = len(queens)
        for col in range(n):
            if all(abs(col - c) not in (0, row_idx - i) for i, c in enumerate(queens)):
                heapq.heappush(queue, (n - len(queens) - 1, queens + (col,)))

solve_and_print_4_queens()