"""
Author: AUTHOR's NAME
Description:
    Here a script to show different control flow sentences using while loops
    The Python Tutorial - More Control Flow Tools - 8.3. The for statement [https://docs.python.org/3/reference/compound_stmts.html#the-for-statement]

Usage:
    python loop_control_02.py
"""

if __name__ == "__main__":
    print("Starting __main__!")
    print("-----------------")
    print("while loop")
    print("-----------------")

    print("Case 01:")
    counter = 0
    while counter <= 5:
        counter = counter + 1
        print("counter = ", counter)
    print("Counter after loop = ", counter)
    print("")
    # --------------------------------------
    print("Case 02:")
    counter = 0
    while counter <= 5:
        print("counter = ", counter)
        counter = counter + 1
    print("Counter after loop = ", counter)
    print("")
    # --------------------------------------

    # --------------------------------------
    print("Case 03:")
    counter = 0
    while counter < 5:
        counter = counter + 1
        print("counter = ", counter)
    print("Counter after loop = ", counter)
    print("")
    # --------------------------------------

    # --------------------------------------
    print("Case 04:")
    counter = 0
    while counter < 5:
        print("counter = ", counter)
        counter = counter + 1
    print("Counter after loop = ", counter)
    print("")
    # --------------------------------------


