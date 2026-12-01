import heapq

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)


def print_board(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


def heuristic(state):
    distance = 0

    for i in range(9):
        tile = state[i]

        if tile != 0:
            goal_index = goal.index(tile)

            distance += abs(i // 3 - goal_index // 3)
            distance += abs(i % 3 - goal_index % 3)

    return distance


def get_neighbors(state):
    neighbors = []
    zero = state.index(0)

    moves = {
        "Up": -3,
        "Down": 3,
        "Left": -1,
        "Right": 1
    }

    for move, delta in moves.items():
        new_pos = zero + delta

        if 0 <= new_pos < 9:

            if move == "Left" and zero % 3 == 0:
                continue

            if move == "Right" and zero % 3 == 2:
                continue

            new_state = list(state)

            new_state[zero], new_state[new_pos] = (
                new_state[new_pos], new_state[zero]
            )

            neighbors.append((tuple(new_state), move))

    return neighbors


def a_star(start, goal):
    pq = []
    heapq.heappush(pq, (heuristic(start), 0, start))

    parent = {}
    visited = set()

    while pq:
        f, g, current = heapq.heappop(pq)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            path = []

            while current != start:
                previous, move = parent[current]
                path.append((current, move))
                current = previous

            path.reverse()
            return path

        for neighbor, move in get_neighbors(current):

            if neighbor not in visited:
                new_g = g + 1
                new_f = new_g + heuristic(neighbor)

                parent[neighbor] = (current, move)

                heapq.heappush(pq, (new_f, new_g, neighbor))

    return None


# Main program
print("INITIAL STATE")
print_board(start)

solution = a_star(start, goal)

if solution:
    print("SOLUTION FOUND\n")

    print("Total moves:", len(solution))
    print()

    for step, (state, move) in enumerate(solution, start=1):
        print(f"STEP {step}: Move blank {move}")
        print_board(state)

    print("Goal state reached!")

else:
    print("No solution found.")