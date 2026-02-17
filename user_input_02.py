"""
Author: AUTHOR's NAME
Description:
    Conversion String to Float

    How to Convert String to Float in Python: Complete Guide with Examples.
    https://www.digitalocean.com/community/tutorials/python-convert-string-to-float

Usage:
    python user_input_02.py
"""


if __name__ == "__main__":
    # single-line comment here
    print("User input:")

    # User input with prompt message
    float_number_u = input("Enter a double number (eg. 1.15):")

    # built-in types: int, float, str
    # type casting
    try:
        float_number = float(float_number_u)
        print("Conversion successful!")
    except ValueError:
        print(f"Could not convert {float_number_u} to an integer.")

    print("Display float ", float_number, type(float_number))