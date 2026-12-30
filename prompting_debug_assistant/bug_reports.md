## Bug Report – bug1.py

- **File name**: bug1.py
- **Summary**: A syntax error prevents the program from running.
- **Root Cause**: The if statement is missing a colon.
- **Resolution**: Added a colon after `if number > 0` as suggested by AI. No manual edits were required.
- **Lesson Learned**: Always check the syntax of conditional statements.

## Bug Report – bug2.py

- **File name**: bug2.py
- **Summary**: The function calculates an incorrect average.
- **Root Cause**: Division occurs before addition due to operator precedence.
- **Resolution**: Changed `a + b / 2` to `(a + b) / 2` as suggested by AI. No manual edits were required.
- **Lesson Learned**: Use parentheses to ensure the correct order of arithmetic operations.

## Bug Report – bug3.py

- **File name**: bug3.py
- **Summary**: The program raises a ZeroDivisionError when given an empty list.
- **Root Cause**: The function divides the total by zero because the list is empty.
- **Resolution**: Added a condition to return None when count equals zero as suggested by AI. No manual edits were required.
- **Lesson Learned**: Always handle empty lists before performing division.

## Bug Report – bug4.c

- **File name**: bug4.c
- **Summary**: The program skips the last element of the array.
- **Root Cause**: The loop condition `i < 4` stops the loop before reaching the last index.
- **Resolution**: Changed `i < 4` to `i < 5` as suggested by AI. No manual edits were required.
- **Lesson Learned**: Always verify loop boundaries and array indexes.

## Bug Report – bug5.js

- **File name**: bug5.js
- **Summary**: The program concatenates values instead of adding them numerically.
- **Root Cause**: The price variable is a string instead of a number.
- **Resolution**: Changed `price + tax` to `Number(price) + tax` as suggested by AI. No manual edits were required.
- **Lesson Learned**: Always verify data types before performing arithmetic operations.