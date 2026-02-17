"""
Author: AUTHOR's NAME
Description:
    Defining matrices usgin built-in lists.
Usage:
    python array_01.py
"""

if __name__ == "__main__":
    print("Array and matrix")
    # initialization 01, defined by user
    rows= 3  # a hardcoded value
    columns = 3
    my_matrix_01 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    # initialization 02
    my_matrix_02 = [[0 for _ in range(3)] for _ in range (3)]
    row_len = len(my_matrix_02) # gets automatically using built-in functions
    col_len = len(my_matrix_02)

    # iterates over a matrix
    print("my_matrix_01")
    for i in range (rows):
        for j in range(columns):
            print(my_matrix_01[i][j], end=" ")
        print("")

    # iterates over a matrix
    print("my_matrix_02")
    for i in range (row_len):
        for j in range(col_len):
            print(my_matrix_02[i][j], end=" ")
        print("")