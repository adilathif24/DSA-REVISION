# Sum of Digits

## Question
Add all digits of a number.

**Example:** 482 → 4 + 8 + 2 = 14.

## Python code
```python
n = 482
n = abs(n)
total = 0

while n > 0:
    digit = n % 10
    total += digit
    n //= 10

print(total)  # 14
```

## Explanation
- `n % 10` extracts the last digit.
- Add it to `total`.
- `n //= 10` removes that digit.
- Repeat until no digits remain.

**Complexity:** O(d) time, O(1) space.

## Practice
Find the digit sum of 9005 (answer: 14) and 12345 (answer: 15).
