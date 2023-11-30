def print_board(board):
    for row in board:
        print(' | '.join(row))
        print('-' * 9)

def check_win(board, player):
    for row in board:
        if all(s == player for s in row):
            return True
    for col in range(3):
        if all(row[col] == player for row in board):
            return True
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

def tic_tac_toe():
    board = [[' ' for _ in range(3)] for _ in range(3)]
    player = 'X'
    moves = 0

    print("Tic-Tac-Toe o'yiniga xush kelibsiz!")

    while moves < 9:
        print_board(board)
        try:
            row = int(input(f"{player} uchun qator (0-2): "))
            col = int(input(f"{player} uchun ustun (0-2): "))
        except ValueError:
            print("Iltimos, son kiriting.")
            continue

        if row not in range(3) or col not in range(3):
            print("Qiymatlar 0 dan 2 gacha bo'lishi kerak.")
            continue
        if board[row][col] != ' ':
            print("Bu joy band, boshqa joyni tanlang.")
            continue

        board[row][col] = player
        moves += 1

        if check_win(board, player):
            print_board(board)
            print(f"Tabriklaymiz! {player} yutdi!")
            return

        player = 'O' if player == 'X' else 'X'

    print_board(board)
    print("Durang!")

if __name__ == "__main__":
    tic_tac_toe()

