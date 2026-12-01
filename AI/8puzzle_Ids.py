def print_board(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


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


def depth_limited_search(state, goal, depth, path, visited):
    if state == goal:
        return path

    if depth == 0:
        return None

    visited.add(state)

    for neighbor, move in get_neighbors(state):
        if neighbor not in visited:
            result = depth_limited_search(
                neighbor, goal, depth - 1,
                path + [move], visited
            )

            if result is not None:
                return result

    return None


def iterative_deepening_search(start, goal):
    depth = 0

    while True:
        visited = set()

        result = depth_limited_search(
            start, goal, depth, [], visited
        )

        if result is not None:
            return result

        depth += 1


# Initial state
start = (1, 2, 3,
          4, 0, 6,
          7, 5, 8)

# Goal state
goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

print("Initial State:")
print_board(start)

solution = iterative_deepening_search(start, goal)

print("Solution moves:", solution)
print("Number of moves:", len(solution))

# Display solution states
state = start

for move in solution:
    print("Move:", move)

    zero = state.index(0)

    if move == "Up":
        new_pos = zero - 3
    elif move == "Down":
        new_pos = zero + 3
    elif move == "Left":
        new_pos = zero - 1
    else:
        new_pos = zero + 1

    state = list(state)
    state[zero], state[new_pos] = state[new_pos], state[zero]
    state = tuple(state)

    print_board(state)