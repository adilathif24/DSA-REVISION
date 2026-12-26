# Conditional Thinking — Pre-DSA

## What is conditional thinking?

Conditional thinking means checking a condition and choosing what the program should do based on whether the condition is true or false. In Python, this is commonly written with `if`, `elif`, and `else`.

## Problem 1 — Even or Odd

**Question:** Given an integer, determine whether it is even or odd.

**Example:** Input: `14` → Output: `Even`

**Logic:** A number divisible by 2 has remainder 0. Use the modulo operator `%`.

**Reference code (not an archived personal submission):**
```python
n = 14
if n % 2 == 0:
    print("Even")
else:
    print("Odd")
```

## Problem 2 — Smallest of Three Numbers

**Question:** Given three numbers, print the smallest.

**Example:** `a=8, b=3, c=5` → `3`

**Logic:** Compare the values using conditions. Handle ties naturally by using less-than-or-equal comparisons.

**Reference code:**
```python
a, b, c = 8, 3, 5
if a <= b and a <= c:
    print(a)
elif b <= a and b <= c:
    print(b)
else:
    print(c)
```

## Problem 3 — Positive, Negative, or Zero

**Question:** Classify an integer as positive, negative, or zero.

**Example:** `-4` → `Negative`

**Reference code:**
```python
n = -4
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")
```

## Problem 4 — Leap Year

**Question:** Check whether a year is a leap year.

**Rule:** A year is a leap year if it is divisible by 400, or divisible by 4 but not by 100.

**Example:** `2024` → `Leap year`; `1900` → `Not a leap year`.

**Reference code:**
```python
year = 2024
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")
```

## Complexity

Each solution performs a fixed number of comparisons or arithmetic operations: **O(1) time** and **O(1) auxiliary space**.

## Interview follow-ups

1. What does the modulo operator return?
2. Why is 1900 not a leap year but 2000 is?
3. How would you find the smallest of four numbers?
4. What happens when two or three inputs are equal?
