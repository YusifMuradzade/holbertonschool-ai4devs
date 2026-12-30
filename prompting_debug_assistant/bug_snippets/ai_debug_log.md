## Bug 1 – bug1.py

**AI Diagnosis**: The if statement is missing a colon, causing a SyntaxError.

**Suggested Fix**: Add a colon after the condition `if number > 0:`.

**Alternative Fixes Tested**: None.

**Result**: Fix works as expected. The program prints "Positive number".

## Bug 2 – bug2.py

**AI Diagnosis**: Incorrect operator precedence causes division to occur before addition, resulting in an incorrect average.

**Suggested Fix**: Change `average = a + b / 2` to `average = (a + b) / 2`.

**Alternative Fixes Tested**: None.

**Result**: Fix works as expected. The program prints 15.0.

## Bug 3 – bug3.py

**AI Diagnosis**: An empty list causes division by zero, raising a ZeroDivisionError.

**Suggested Fix**: Add `if count == 0:` followed by `return None` before the division.

**Alternative Fixes Tested**: None.

**Result**: Fix works as expected. The program returns None for an empty list.

## Bug 4 – bug4.c

**AI Diagnosis**: The loop condition `i < 4` prevents the last element of the array from being printed.

**Suggested Fix**: Change `i < 4` to `i < 5`.

**Alternative Fixes Tested**: None.

**Result**: Fix works as expected. The program prints all five elements.

## Bug 5 – bug5.js

**AI Diagnosis**: The price variable is a string, causing concatenation instead of numerical addition.

**Suggested Fix**: Change `const total = price + tax;` to `const total = Number(price) + tax;`.

**Alternative Fixes Tested**: None.

**Result**: Fix works as expected. The program prints 120.