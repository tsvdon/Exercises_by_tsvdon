CHESSBOARD_SIZE = 8


def print_board(chessboard):
    for row in chessboard:
        print(*row, sep=' ')
    print()


def is_attacked(row, col, rows_set, cols_set, l_diagonals_set, r_diagonals_set):
    return row in rows_set or col in cols_set or (col - row) in l_diagonals_set or (col + row) in r_diagonals_set


def place_queen(chessboard, row, col, rows_set, cols_set, l_diagonals_set, r_diagonals_set):
    chessboard[row][col] = '*'
    rows_set.add(row)
    cols_set.add(col)
    l_diagonals_set.add(col - row)
    r_diagonals_set.add(col + row)


def remove_queen(chessboard, row, col, rows_set, cols_set, l_diagonals_set, r_diagonals_set):
    chessboard[row][col] = '-'
    rows_set.remove(row)
    cols_set.remove(col)
    l_diagonals_set.remove(col - row)
    r_diagonals_set.remove(col + row)


def place_queens(chessboard, row, rows_set, cols_set, l_diagonals_set, r_diagonals_set):
    if row == CHESSBOARD_SIZE:
        print_board(chessboard)
        return

    for col in range(CHESSBOARD_SIZE):
        if not is_attacked(row, col, rows_set, cols_set, l_diagonals_set, r_diagonals_set):
            place_queen(chessboard, row, col, rows_set, cols_set, l_diagonals_set, r_diagonals_set)
            place_queens(chessboard, row + 1, rows_set, cols_set, l_diagonals_set, r_diagonals_set)
            remove_queen(chessboard, row, col, rows_set, cols_set, l_diagonals_set, r_diagonals_set)


def run():
    chessboard = [['-'] * CHESSBOARD_SIZE for _ in range(CHESSBOARD_SIZE)]
    #print(chessboard)
    rows_set = set()
    cols_set = set()
    l_diagonals_set = set()
    r_diagonals_set = set()
    place_queens(chessboard, 0, rows_set, cols_set, l_diagonals_set, r_diagonals_set)


run()