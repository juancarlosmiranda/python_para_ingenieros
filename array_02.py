"""
Author: AUTHOR's NAME
Description:
    Defining matrices usgin built-in lists.
Usage:
    python array_01.py
"""

if __name__ == "__main__":
    print("Array and matrix")

    # initialization 02
    my_matrix_01 = [[0 for _ in range(3)] for _ in range (3)]
    row_len = len(my_matrix_01) # gets automatically using built-in functions
    col_len = len(my_matrix_01)


    # iterates over a matrix
    print("my_matrix_01")
    for i in range (row_len):
        for j in range(col_len):
            print(my_matrix_01[i][j], end=" ")
        print("")

    # -----------------------------
    value_from_matrix = my_matrix_01[1][1]
    my_matrix_01[1][1] = 100
    # -----------------------------

    print("my_matrix_01")
    for i in range (row_len):
        for j in range(col_len):
            print(f"|{my_matrix_01[i][j]: 5d}", end=" ")
        print("|")

    print("value_from_matrix = ", value_from_matrix)