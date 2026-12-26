# Perfect Number

## Question
A positive integer is perfect if the sum of its positive proper divisors (excluding itself) equals the number.

**Example:** 6 → divisors 1, 2, 3; sum = 6.

## Python code
```python
n = 28
total = 0

for i in range(1, n):
    if n % i == 0:
        total += i

print(total == n)  # True
```

## Explanation
Check every smaller positive integer. If it divides n exactly, add it. Compare the sum with n.

**Complexity:** O(n) time, O(1) space. A square-root optimization can be learned later.

## Practice
6 → True; 28 → True; 12 → False.
