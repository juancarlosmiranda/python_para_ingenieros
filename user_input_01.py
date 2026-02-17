"""
Author: AUTHOR's NAME
Description:
    It is a script that shows how to manage: integers and float numbers, strings.

    7. Input and Output. https://docs.python.org/3/tutorial/inputoutput.html

Usage:
    python user_input_01.py
"""


if __name__ == "__main__":
    # single-line comment here
    print("User input:")

    # User input with prompt message
    int_number_u = input("Enter an integer number (eg. 1234):")
    float_number_u = input("Enter a double number (eg. 1.15):")
    str_data_u = input("Enter a string data: ")

    # built-in types: int, float, str
    # type casting
    int_number = int(int_number_u)
    float_number = float(float_number_u)
    # string_data = input("Enter a string data: ")

    # display results on the screen
    print("------------------------------")
    print("Display results on the Screen")
    print("------------------------------")
    print("Display integers ", int_number, "is", type(int_number))
    print("Display float ", float_number, type(float_number))
    print("Display string data: ", str_data_u, type(str_data_u))
    pass