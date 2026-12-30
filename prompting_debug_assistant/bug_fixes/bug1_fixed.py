#!/usr/bin/python3
def check_number(number):
    if number > 0:
        print("Positive number")
    elif number < 0:
        print("Negative number")
    else:
        print("Zero")


number = 10
check_number(number)