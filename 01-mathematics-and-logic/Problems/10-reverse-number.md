# Reverse a Number

## Question
Reverse the decimal digits of a number.

**Example:** 1234 → 4321.

## Python code
```python
n = 1234
sign = -1 if n < 0 else 1
n = abs(n)
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n //= 10

print(sign * reverse)  # 4321
```

## Explanation
Take the last digit, shift the current reversed number one decimal place left by multiplying by 10, then append the extracted digit.

**Complexity:** O(d) time, O(1) space.

## Dry run
For 123: reverse becomes 3 → 32 → 321.

## Practice
Reverse 7002 → 2007; reverse -54 → -45.
