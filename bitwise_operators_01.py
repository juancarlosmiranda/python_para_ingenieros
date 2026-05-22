
if __name__ == "__main__":
    # single-line comment here
    print("STARTING __main__!")
    print("Bitwise operators")

    # Assigning variables with hexadecimal values
    mask = 0b11111111 # mask for 8 digits
    binary_number_01 = 0b00000111
    binary_number_02 = 0b00000100

    # Bitwise operations
    bynary_result_not = ~binary_number_01
    bynary_result_not_complemented = ~binary_number_01 & mask
    bynary_result_and = binary_number_01 & binary_number_02
    bynary_result_or = binary_number_01 | binary_number_02
    bynary_result_xor = binary_number_01 ^ binary_number_02

    left_shift = binary_number_01 << 1
    right_shift = binary_number_01 >> 1

    # Printing results
    print(f"binary_number_01 {binary_number_01:08b}")
    print(f"binary_number_02 {binary_number_02:08b}")

    print(f"Left shift       {left_shift:08b}")
    print(f"Rigth shift      {right_shift:08b}")

    print(f"Bitwise NOT      {bynary_result_not:08b}")
    print(f"Bitwise NOT C    {bynary_result_not_complemented:08b}")
    print(f"Bitwise AND      {bynary_result_and:08b}")
    print(f"Bitwise OR       {bynary_result_or:08b}")
    print(f"Bitwise XOR      {bynary_result_xor:08b}")
