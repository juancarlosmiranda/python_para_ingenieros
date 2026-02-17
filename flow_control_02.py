"""
Author: AUTHOR's NAME
Description:
    Here a script to show different control flow sentences
    The Python Tutorial - More Control Flow Tools - 4.1. if Statements. [https://docs.python.org/3/tutorial/controlflow.html#if-statements]

Usage:
    python flow_control_02.py
"""

if __name__ == "__main__":
    print("Starting __main__!")
    # simple user input here
    print("Show control flow sentences!")
    # user input to be processed with control flows
    a_number = int(input("a_number = "))

    # relational operators
    #  > (greather than), < (less than), == (equal to), >= (greather than or equal), <= (less than or equal), != (distintc)
    if a_number < 0:
        print(f"a_number less than 0 {a_number}, is NEGATIVE NUMBER!")
    else:
        print(f" a_number is equal to 0 or is greater than 0 {a_number}")
        if a_number == 0:
            print(f"a_number is equal to cero {a_number}")
        else:
            print(f"a_number greater than cero {a_number}, is a POSITIVE NUMBER!")
        pass  # I put this to organize the code, this sentence is not necessary
    pass

    user_input = int(input("Enter a number here >>"))
    print(f"The user entered = {user_input}")
    # logic operators: and, or, not.
    if (user_input == 0) and (a_number > 0):
        print("user_input == 0 and a_number is a POSITIVE NUMBER")
    else:
        print(f"something is not fulfilling the condition! user_input = {user_input}  a_number = {a_number}" )
    pass

    # boolean values
    a_flag = True
    if not a_flag:
        print("applying the not operator, a_flag = False")

    if a_flag:
        print("a_flag = True")
    else:
        print("a_flag = False")
