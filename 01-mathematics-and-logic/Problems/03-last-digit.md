# Find the Last Digit

## Question
Given an integer, find its last digit.

**Example:** `n = 4827` → `7`

## Python code
```python
n = 4827
last_digit = abs(n) % 10
print(last_digit)  # 7
```

## Explanation
The modulo operator `%` gives the remainder. Dividing by 10 leaves the final decimal digit as the remainder. `abs` handles negative inputs consistently.

**Complexity:** O(1) time, O(1) space.

## Practice
Find the last digit of 900, 12345 and -76.
