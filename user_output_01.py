"""
Author: AUTHOR's NAME
Description:
    It is a script that shows how to manage flow control structures

    7. Input and Output. https://docs.python.org/3/tutorial/inputoutput.html

Usage:
    python flow_control_01.py
"""

if __name__ == "__main__":
    # single-line comment here
    print("User output:")

    # built-in types: int, float, str
    # type casting
    int_number = 1234
    float_number = 123456.123456
    boolean_value = True
    char_value = 'a'
    string_data = "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."

    print("------------------------------")
    print("Formatted printing")
    print("------------------------------")
    print(f"Shows an integer a without format |{int_number}|")
    print(f"                                  |{int_number:10d}|")
    print(f"                                  |{int_number:->10d}|")
    print(f"                                  |{int_number:-<10d}|")
    print(f"                                  |{int_number:5d}|")
    print("")
    print(f"Shows a float without format |{float_number}|")
    print(f"                             |{float_number:.2f}|")
    print(f"                             |{float_number:.5f}|")
    print(f"                             |{float_number:<20.5f}|")
    print(f"                             |{float_number:-<20.2f}|")
    print(f"                             |{float_number:->20.2f}|")
    print("")
    print("String data original = ", string_data)
    print("String data original = " + string_data)
    print(f"String data original = {string_data}")
    print("")
