"""
Author: AUTHOR's NAME
Description:
    It is a script that shows how to manage: integers and float numbers, strings.

    7. Input and Output. https://docs.python.org/3/tutorial/inputoutput.html

Usage:
    python flow_control_01.py
"""

if __name__ == "__main__":
    # single-line comment here
    print("Flow control:")

    # built - in types: integer
    test_value = 100
    limit = 90

    # --------------------------------------------------------------------
    # if statement
    #  --------------------------------------------------------------------
    if (test_value < limit):
        print("test_value < limit")

    # --------------------------------------------------------------------
    # if - else statement
    #  --------------------------------------------------------------------
    if test_value < limit:
        print("test_value < limit")
    else:
        print("Maybe ... test_value >= limit")
        if test_value == limit:
            print("test_value == limit")
        else:
            print("test_value > limit")

    # --------------------------------------------------------------------
    # if - elif statement
    # --------------------------------------------------------------------
    test_score = 76
    grade = 'A'

    if test_score >= 90:
        grade = 'A'
    elif test_score >= 80:
        grade = 'B'
    elif test_score >= 70:
        grade = 'C'
    elif test_score >= 60:
        grade = 'D'
    else:
        grade = 'F'

    # Shows results
    print("Grade = " + grade)
