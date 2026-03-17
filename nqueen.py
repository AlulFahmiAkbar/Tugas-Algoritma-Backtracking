import os
import time

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_board(board):
    clear()
    print("Visualisasi Algoritma Backtracking - N Queens\n")
    for row in board:
        print(" ".join(row))
    time.sleep(0.5)


def is_safe(board, row, col, N):

    # cek kolom
    for i in range(row):
        if board[i][col] == "Q":
            return False

    # diagonal kiri atas
    i, j = row-1, col-1
    while i >= 0 and j >= 0:
        if board[i][j] == "Q":
            return False
        i -= 1
        j -= 1

    # diagonal kanan atas
    i, j = row-1, col+1
    while i >= 0 and j < N:
        if board[i][j] == "Q":
            return False
        i -= 1
        j += 1

    return True


def solve(board, row, N):

    if row == N:
        print_board(board)
        print("\nSolusi ditemukan!")
        return True

    for col in range(N):

        board[row][col] = "Q"
        print_board(board)

        if is_safe(board, row, col, N):

            if solve(board, row+1, N):
                return True

        board[row][col] = "."
        print_board(board)

    return False


def main():

    N = int(input("Masukkan jumlah Queen (N): "))

    board = [["." for _ in range(N)] for _ in range(N)]

    print("\nMemulai pencarian solusi...\n")
    time.sleep(1)

    if not solve(board, 0, N):
        print("Tidak ada solusi")


main()