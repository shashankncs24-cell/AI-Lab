# Alpha-Beta Pruning Algorithm

def alpha_beta(node, depth, alpha, beta, maximizing_player):

    # If leaf node is reached
    if depth == 0:
        return node

    if maximizing_player:
        best = float('-inf')

        for child in node:
            value = alpha_beta(child, depth - 1,
                              alpha, beta, False)

            best = max(best, value)
            alpha = max(alpha, best)

            # Alpha-Beta pruning
            if alpha >= beta:
                print("Pruning remaining MAX branches")
                break

        return best

    else:
        best = float('inf')

        for child in node:
            value = alpha_beta(child, depth - 1,
                              alpha, beta, True)

            best = min(best, value)
            beta = min(beta, best)

            # Alpha-Beta pruning
            if alpha >= beta:
                print("Pruning remaining MIN branches")
                break

        return best


# Game tree
tree = [
    [3, 5],   # Left MIN node
    [2, 9]    # Right MIN node
]

# Start the algorithm
result = alpha_beta(tree, 2,
                   float('-inf'),
                   float('inf'),
                   True)

print("Optimal value:", result)