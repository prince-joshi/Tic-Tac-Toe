# Python Program for Tic Tac Toe

# Display the game board
def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


# Check if the current player has won
def check_win(board, player):
    for i in range(3):
        if all(cell == player for cell in board[i]):
            return True

        if all(board[row][i] == player for row in range(3)):
            return True

    if all(board[i][i] == player for i in range(3)):
        return True

    if all(board[i][2 - i] == player for i in range(3)):
        return True

    return False


# Check if the game is a draw
def check_draw(board):
    for row in board:
        for cell in row:
            if cell == " ":
                return False

    return True


# Start the game
def play_game():

    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"

    while True:

        print_board(board)

        # Get player input
        try:
            row = int(input(f"Player {current_player}, enter row (0, 1, or 2): "))
            column = int(input(f"Player {current_player}, enter column (0, 1, or 2): "))
        except ValueError:
            print("Please enter a valid number.\n")
            continue

        # Check if row and column are within range
        if row not in range(3) or column not in range(3):
            print("Please enter values between 0 and 2.\n")
            continue

        # Place the player's symbol
        if board[row][column] == " ":

            board[row][column] = current_player

            if check_win(board, current_player):
                print_board(board)
                print(f"Player {current_player} wins!")
                break

            if check_draw(board):
                print_board(board)
                print("It's a tie!")
                break

            # Switch player
            current_player = "O" if current_player == "X" else "X"

        else:
            print("That cell is already occupied. Try again.\n")


play_game()