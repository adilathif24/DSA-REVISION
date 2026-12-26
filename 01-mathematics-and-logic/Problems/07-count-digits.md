# Count Digits in a Number

## Question
Count how many decimal digits are present in an integer. Zero has one digit.

**Example:** 5072 → 4.

## Python code
```python
n = 5072
n = abs(n)
count = 0

if n == 0:
    count = 1
else:
    while n > 0:
        count += 1
        n //= 10

print(count)  # 4
```

## Explanation
Each integer division by 10 removes the last digit. Count how many times this can happen before the number becomes zero.

**Complexity:** O(d) time, where d is the number of digits; O(1) space.

## Practice with answers
- 8 → 1 digit
- 12000 → 5 digits
- -456 → 3 digits
