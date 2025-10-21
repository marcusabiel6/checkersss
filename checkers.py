# checkers.py
# Simple Console-Based Checkers Game in Python

def create_board():
    board = []
    for row in range(8):
        board_row = []
        for col in range(8):
            if (row + col) % 2 == 0:
                board_row.append(" ")  # Empty white square
            else:
                if row < 3:
                    board_row.append("b")  # Black piece
                elif row > 4:
                    board_row.append("r")  # Red piece
                else:
                    board_row.append(".")  # Empty black square
        board.append(board_row)
    return board

def print_board(board):
    print("  0 1 2 3 4 5 6 7")
    for i, row in enumerate(board):
        print(f"{i} " + " ".join(row))
    print()

def get_moves(board, row, col):
    piece = board[row][col]
    moves = []
    if piece.lower() == "r":
        directions = [(-1, -1), (-1, 1)]
    elif piece.lower() == "b":
        directions = [(1, -1), (1, 1)]
    if piece.isupper():  # King
        directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    
    for dr, dc in directions:
        r, c = row + dr, col + dc
        if 0 <= r < 8 and 0 <= c < 8 and board[r][c] == ".":
            moves.append((r, c))
        # Check for jumps
        r2, c2 = row + 2*dr, col + 2*dc
        if 0 <= r2 < 8 and 0 <= c2 < 8 and board[r2][c2] == ".":
            if board[r + dr][c + dc].lower() not in [piece.lower(), " " , "."]:
                moves.append((r2, c2))
    return moves

def make_move(board, start, end):
    sr, sc = start
    er, ec = end
    piece = board[sr][sc]
    board[er][ec] = piece
    board[sr][sc] = "."
    # Remove jumped piece
    if abs(er - sr) == 2:
        board[(er+sr)//2][(ec+sc)//2] = "."
    # Promote to king
    if piece == "r" and er == 0:
        board[er][ec] = "R"
    if piece == "b" and er == 7:
        board[er][ec] = "B"

def has_moves(board, player):
    for r in range(8):
        for c in range(8):
            if board[r][c].lower() == player:
                if get_moves(board, r, c):
                    return True
    return False

def main():
    board = create_board()
    current_player = "r"
    while True:
        print_board(board)
        if not has_moves(board, current_player):
            print(f"{'Red' if current_player == 'r' else 'Black'} has no moves left. Game Over!")
            break
        print(f"{'Red' if current_player == 'r' else 'Black'}'s turn")
        try:
            sr = int(input("Enter row of piece to move: "))
            sc = int(input("Enter column of piece to move: "))
            moves = get_moves(board, sr, sc)
            if not moves:
                print("No moves available for this piece. Try again.")
                continue
            print(f"Possible moves: {moves}")
            er = int(input("Enter row to move to: "))
            ec = int(input("Enter column to move to: "))
            if (er, ec) in moves:
                make_move(board, (sr, sc), (er, ec))
                current_player = "b" if current_player == "r" else "r"
            else:
                print("Invalid move. Try again.")
        except ValueError:
            print("Invalid input. Enter numbers 0-7.")
        except IndexError:
            print("Invalid coordinates. Enter numbers 0-7.")

if __name__ == "__main__":
    main()
