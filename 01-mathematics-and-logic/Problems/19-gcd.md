# Greatest Common Divisor (GCD)

## Question
Find the greatest positive integer that divides both a and b.

**Example:** GCD(24, 18) = 6.

## Python code — Euclidean algorithm
```python
a = 24
b = 18

while b != 0:
    a, b = b, a % b

print(abs(a))  # 6
```

## Explanation
The key property is gcd(a, b) = gcd(b, a % b). Repeat until the remainder becomes zero. The remaining non-zero value is the GCD.

**Complexity:** O(log(min(a,b))) time, O(1) space.

## Practice
GCD(12, 8) = 4; GCD(7, 9) = 1.
