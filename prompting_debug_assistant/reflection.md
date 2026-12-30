# Reflection on AI-Assisted Debugging

## Introduction

I used AI to investigate five bugs across Python, C, and JavaScript. For each snippet, I compared the original behavior with the expected result, reviewed the AI’s explanation, and checked the proposed change against test results. I wanted to find out how much I could trust a diagnosis when a program ran without reporting an error.

## AI Strengths

The missing colon in `bug1.py` was the easiest bug for the AI to solve. Python pointed to the exact line, and the AI explained why the program stopped before it could classify a number. Adding the colon allowed all three cases to run, including zero.

I found the AI more useful when the output looked plausible. In `bug2.py`, the program printed `20.0` for inputs 10 and 20. The AI explained that Python divided only the second number by two. Seeing the expression written as `10 + (20 / 2)` helped me understand why the answer was wrong. I could then check the corrected calculation by hand.

The JavaScript example showed how much information a short explanation can reveal. Once the AI identified `'100'` as a string, I understood why adding 20 produced `10020`. Testing a decimal price also confirmed that the conversion preserved the fractional part.

## AI Weaknesses

I consider the C loop in `bug4.c` the hardest case for the AI to solve reliably. Changing `i < 4` to `i < 5` restored the missing final element. Both tests passed, but both arrays contained exactly five elements. If someone added a sixth element tomorrow, the same bug would return. The AI solved the immediate problem while leaving the loop dependent on a fixed array length.

## Human Role

The empty list in `bug3.py` required the most human judgment. The traceback explained why division failed, but it could not tell me what an empty list should mean. The intended behavior called for `None`. Comparing `[]` with `[0]` showed why that decision mattered. Returning zero for both would make missing data indistinguishable from a measured average of zero.

All twelve tests passed without additional manual fixes. That gave me high confidence in the suggestions for the tested inputs. My confidence was lower for inputs the tests never covered.

## Conclusion

Overall, AI made debugging feel faster because it connected each symptom to a specific operation I could inspect. In a real project, I would give the AI a failing example and the expected behavior, then ask what could still break after the proposed change. For the C loop, my next test would vary the array length. That single test would tell me more about the fix than another five-element example.