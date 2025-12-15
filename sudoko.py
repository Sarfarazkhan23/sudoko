import random
import copy

SIZE = 9
EMPTY = 0

def print_board(board):
    print("\n    0 1 2   3 4 5   6 7 8")
    for i in range(SIZE):
        if i % 3 == 0:
            print("  -------------------------")
        print(i, "|", end=" ")
        for j in range(SIZE):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            print(board[i][j] if board[i][j] != 0 else ".", end=" ")
        print("|")
    print("  -------------------------")

def is_valid(board, row, col, num):
    for i in range(SIZE):
        if board[row][i] == num or board[i][col] == num:
            return False

    box_x = (col // 3) * 3
    box_y = (row // 3) * 3
    for i in range(box_y, box_y + 3):
        for j in range(box_x, box_x + 3):
            if board[i][j] == num:
                return False
    return True

def find_empty(board):
    for i in range(SIZE):
        for j in range(SIZE):
            if board[i][j] == EMPTY:
                return i, j
    return None

def solve(board):
    empty = find_empty(board)
    if not empty:
        return True

    row, col = empty
    nums = list(range(1, 10))
    random.shuffle(nums)

    for num in nums:
        if is_valid(board, row, col, num):
            board[row][col] = num
            if solve(board):
                return True
            board[row][col] = EMPTY

    return False

def generate_full_board():
    board = [[EMPTY for _ in range(SIZE)] for _ in range(SIZE)]
    solve(board)
    return board

def remove_numbers(board, difficulty=40):
    removed = 0
    while removed < difficulty:
        row = random.randint(0, 8)
        col = random.randint(0, 8)
        if board[row][col] != EMPTY:
            board[row][col] = EMPTY
            removed += 1
    return board

def is_complete(board):
    return all(EMPTY not in row for row in board)

def main():
    full_board = generate_full_board()
    puzzle = remove_numbers(copy.deepcopy(full_board), difficulty=45)
    original = copy.deepcopy(puzzle)

    while True:
        print_board(puzzle)
        if is_complete(puzzle):
            print("🎉 Congratulations! You solved the Sudoku!")
            break

        move = input("Enter row col number (or 'q' to quit): ").lower()
        if move == 'q':
            print("Game exited.")
            break

        try:
            row, col, num = map(int, move.split())
            if original[row][col] != EMPTY:
                print("❌ Cannot change fixed cell.")
            elif num < 1 or num > 9:
                print("❌ Number must be 1–9.")
            elif is_valid(puzzle, row, col, num):
                puzzle[row][col] = num
            else:
                print("❌ Invalid move.")
        except:
            print("❌ Format: row col number")

if __name__ == "__main__":
    main()