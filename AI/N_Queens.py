import random

N = 8

def calculate_heuristic(board):
    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):

            # Same row or diagonal
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts


def get_best_neighbor(board):
    best_board = board[:]
    best_heuristic = calculate_heuristic(board)

    for col in range(N):
        for row in range(N):

            if board[col] != row:
                neighbor = board[:]
                neighbor[col] = row

                h = calculate_heuristic(neighbor)

                if h < best_heuristic:
                    best_heuristic = h
                    best_board = neighbor

    return best_board, best_heuristic


def hill_climbing():
    restart = 0

    while True:
        restart += 1

        # Random initial state
        board = [random.randint(0, N - 1) for _ in range(N)]

        print("\nRestart:", restart)
        print("Initial Board:", board)

        while True:
            current_h = calculate_heuristic(board)

            print("Current Board:", board)
            print("Heuristic:", current_h)

            if current_h == 0:
                print("\nSolution Found!")
                return board

            neighbor, neighbor_h = get_best_neighbor(board)

            # Stop if no better neighbor exists
            if neighbor_h >= current_h:
                print("Local optimum reached. Restarting...")
                break

            board = neighbor


def print_board(board):
    print("\nChess Board:")

    for row in range(N):
        for col in range(N):
            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


solution = hill_climbing()

print("\nFinal Solution:", solution)
print_board(solution)
print("Heuristic value:", calculate_heuristic(solution))