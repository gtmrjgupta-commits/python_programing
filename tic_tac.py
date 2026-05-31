# Simple Tic Tac Toe Game

board = [" ", " ", " ",
         " ", " ", " ",
         " ", " ", " "]

player = "X"

while True:

    # Display board
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])

    # Player input
    move = int(input("Player " + player + " enter position (0-8): "))

    # Check empty position
    if board[move] == " ":
        board[move] = player
    else:
        print("Position already taken")
        continue

    # Winning conditions
    if (
        (board[0] == board[1] == board[2] == player) or
        (board[3] == board[4] == board[5] == player) or
        (board[6] == board[7] == board[8] == player) or
        (board[0] == board[3] == board[6] == player) or
        (board[1] == board[4] == board[7] == player) or
        (board[2] == board[5] == board[8] == player) or
        (board[0] == board[4] == board[8] == player) or
        (board[2] == board[4] == board[6] == player)
    ):
        print("Player", player, "wins!")
        break

    # Draw condition
    if " " not in board:
        print("Match Draw!")
        break

    # Change player
    if player == "X":
        player = "O"
    else:
        player = "X"
