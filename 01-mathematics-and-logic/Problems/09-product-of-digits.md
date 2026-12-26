# Product of Digits

## Question
Multiply all digits of a non-negative integer.

**Example:** 234 → 2 × 3 × 4 = 24.

## Python code
```python
n = 234
product = 1

if n == 0:
    product = 0
else:
    while n > 0:
        digit = n % 10
        product *= digit
        n //= 10

print(product)  # 24
```

## Explanation
Start with 1 because it is the multiplicative identity. Extract each digit and multiply it into the result. Handle zero separately.

**Complexity:** O(d) time, O(1) space.

## Practice
- 123 → 6
- 105 → 0
