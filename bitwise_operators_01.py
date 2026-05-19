
if __name__ == "__main__":
    # single-line comment here
    print("STARTING __main__!")
    print("Bitwise operators")

    # Assigning variables with hexadecimal values
    binary_number_01 = 0b1001
    binary_number_02 = 0b1000

    # Bitwise operations
    bynary_result_and = binary_number_01 & binary_number_02
    bynary_result_or = binary_number_01 | binary_number_02
    bynary_result_xor = binary_number_01 ^ binary_number_02

    left_shift = binary_number_01 << 1
    right_shift = binary_number_01 >> 1

    # Printing results
    print(f"Left shift {left_shift:08b}")
    print(f"Rigth shift {right_shift:08b}")


    print(f"Bitwise AND {bynary_result_and:08b}")
    print(f"Bitwise OR {bynary_result_or:08b}")
    print(f"Bitwise XOR {bynary_result_xor:08b}")