# Conditions and Logical Thinking

**Status:** Practised

A condition evaluates to True or False. Conditional statements select which block runs.

```python
if condition:
    pass
elif another_condition:
    pass
else:
    pass
```

### Thinking process
1. Identify possible cases.
2. Convert each case into a Boolean condition.
3. Check boundary values.
4. Ensure all valid inputs are handled.

### Pre-DSA questions studied
1. Even or odd.
2. Smallest of three numbers.
3. Positive, negative or zero.
4. Leap year.

The exact submitted code for these early exercises is unavailable in the current record, so no code is attributed to me here.

### Reference example — not my submitted code
```python
number = 12
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

### Edge cases
- Zero is even, but neither positive nor negative.
- Smallest-of-three must handle equal values.
- Leap year: divisible by 400, or divisible by 4 but not by 100.

### Interview follow-ups
Why is zero even? What if two values tie for smallest? Why is a century year not always a leap year?