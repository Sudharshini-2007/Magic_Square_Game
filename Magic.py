def display_board(board):
    print("\n")
    print(f" {board[0] or ' '} | {board[1] or ' '} | {board[2] or ' '} ")
    print("---+---+---")
    print(f" {board[3] or ' '} | {board[4] or ' '} | {board[5] or ' '} ")
    print("---+---+---")
    print(f" {board[6] or ' '} | {board[7] or ' '} | {board[8] or ' '} ")
    print()


def get_valid_move(board, used_numbers, player):
    while True:
        try:
            position = int(input(f"{player}, enter position (1-9): "))
            number = int(input(f"{player}, enter number (1-9): "))

            if position < 1 or position > 9:
                print("Invalid position! Choose between 1 and 9.")
                continue

            if number < 1 or number > 9:
                print("Invalid number! Choose between 1 and 9.")
                continue

            if board[position - 1] != 0:
                print("That position is already filled!")
                continue

            if number in used_numbers:
                print("That number has already been used!")
                continue

            return position, number

        except ValueError:
            print("Please enter numbers only!")


def check_winner(board):
    winning_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if board[a] != 0 and board[b] != 0 and board[c] != 0:
            if board[a] + board[b] + board[c] == 15:
                return True

    return False


def check_draw(board):
    return all(value != 0 for value in board)


def main():
    board = [0] * 9
    used_numbers = set()

    player = "Player 1"

    print("===== MAGIC SQUARE GAME =====")
    print("Position numbers:")
    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")

    while True:
        position, number = get_valid_move(
            board, used_numbers, player
        )

        board[position - 1] = number
        used_numbers.add(number)

        display_board(board)

        if check_winner(board):
            print(f"🎉 {player} wins!")
            break

        if check_draw(board):
            print("🤝 Game Draw!")
            break

        if player == "Player 1":
            player = "Player 2"
        else:
            player = "Player 1"


if __name__ == "__main__":
    main()