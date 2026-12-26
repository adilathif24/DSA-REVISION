# Digit-Based Problems

**Status:** Not started — roadmap topic

For a non-negative integer: last digit is `n % 10`; remove last digit with `n // 10`.

### Reference example — sum of digits; not my submitted code
```python
n = 538
total = 0
while n > 0:
    digit = n % 10
    total += digit
    n //= 10
print(total)  # 16
```

### Practice ladder
1. Count digits.
2. Sum digits.
3. Multiply digits.
4. Reverse a number.
5. Check numeric palindrome.
6. Check Armstrong number.
7. Find largest digit.
8. Count even and odd digits.

Handle zero and negative input deliberately. Explain why modulo extracts the last digit and integer division removes it.