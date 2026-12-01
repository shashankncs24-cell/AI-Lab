import math

board = [" " for _ in range(9)]

def print_board():
    print()
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("-" * 9)
    print()

def check_winner(player):
    win_positions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for position in win_positions:
        if all(board[i] == player for i in position):
            return True
    return False

def is_draw():
    return " " not in board

def minimax(is_maximizing):
    if check_winner("O"):
        return 1
    if check_winner("X"):
        return -1
    if is_draw():
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best_score = max(score, best_score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best_score = min(score, best_score)

        return best_score

def computer_move():
    best_score = -math.inf
    best_move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    board[best_move] = "O"
    print("Computer chose position:", best_move + 1)

def player_move():
    while True:
        try:
            move = int(input("Enter position (1-9): ")) - 1

            if move < 0 or move > 8:
                print("Enter a number between 1 and 9.")
            elif board[move] != " ":
                print("Position already occupied! Try again.")
            else:
                board[move] = "X"
                break

        except ValueError:
            print("Please enter a valid number.")

def play_game():
    print("=== TIC TAC TOE ===")
    print("You are X | Computer is O")
    print("Choose positions from 1 to 9:")
    print("""
     1 | 2 | 3
    ---+---+---
     4 | 5 | 6
    ---+---+---
     7 | 8 | 9
    """)

    while True:
        print_board()
        player_move()

        if check_winner("X"):
            print_board()
            print("Congratulations! You won!")
            break

        if is_draw():
            print_board()
            print("Game Draw!")
            break

        computer_move()

        if check_winner("O"):
            print_board()
            print("Computer wins!")
            break

        if is_draw():
            print_board()
            print("Game Draw!")
            break

play_game()