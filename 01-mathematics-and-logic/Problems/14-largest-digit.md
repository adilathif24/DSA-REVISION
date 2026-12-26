# Find the Largest Digit

## Question
Find the maximum digit in an integer.

**Example:** 5832 → 8.

## Python code
```python
n = abs(5832)
largest = 0

while n > 0:
    digit = n % 10
    if digit > largest:
        largest = digit
    n //= 10

print(largest)  # 8
```

## Explanation
Extract each digit using modulo 10 and keep the greatest value seen. Initializing to zero handles all decimal digits; it also gives the expected result for n=0.

**Complexity:** O(d) time, O(1) space.

## Practice
7091 → 9; 444 → 4; 0 → 0.
