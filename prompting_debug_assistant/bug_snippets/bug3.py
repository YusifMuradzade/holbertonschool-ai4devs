#!/usr/bin/python3
def calculate_average(numbers):
    total = sum(numbers)
    count = len(numbers)
    average = total / count
    return average


numbers = []

result = calculate_average(numbers)

print(result)