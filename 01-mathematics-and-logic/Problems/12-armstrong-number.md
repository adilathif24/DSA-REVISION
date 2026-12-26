# Armstrong Number

## Question
A number is an Armstrong number when the sum of each digit raised to the number of digits equals the original number.

**Example:** 153 = 1³ + 5³ + 3³ = 153.

## Python code
```python
n = 153
original = n
digits = len(str(abs(n)))
total = 0

if n >= 0:
    while n > 0:
        digit = n % 10
        total += digit ** digits
        n //= 10
    if original == 0:
        total = 0
    print(total == original)  # True
else:
    print(False)
```

## Explanation
Count the digits first. For every digit, raise it to that count and add the result. Compare the total with the original number.

**Complexity:** O(d) digit iterations; O(1) auxiliary space (excluding integer representation).

## Practice
153 → True; 370 → True; 123 → False; 9474 → True.
