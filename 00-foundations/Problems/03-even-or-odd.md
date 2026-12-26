# Even or Odd

## Question
Determine whether an integer is even or odd.

**Example:** 14 → Even.

## Python code
```python
n = 14
if n % 2 == 0:
    print("Even")
else:
    print("Odd")
```

## Explanation
An even number is divisible by 2 with remainder zero. The modulo operator gives the remainder.

**Complexity:** O(1) time, O(1) space.

## Practice answers
- 0 → Even
- -8 → Even
- 17 → Odd
