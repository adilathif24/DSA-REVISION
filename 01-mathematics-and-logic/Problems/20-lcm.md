# Least Common Multiple (LCM)

## Question
Find the smallest positive number divisible by both a and b.

Formula for non-zero a and b: `LCM(a,b) = abs(a*b) // GCD(a,b)`.

## Python code
```python
a = 12
b = 18

x, y = a, b
while y != 0:
    x, y = y, x % y

if a == 0 or b == 0:
    lcm = 0
else:
    lcm = abs(a * b) // abs(x)

print(lcm)  # 36
```

## Explanation
First calculate GCD using Euclid's algorithm. Then use the relationship between GCD and LCM. If either input is zero, LCM is defined as zero.

**Complexity:** O(log(min(a,b))) time, O(1) space.

## Practice
LCM(4, 6) = 12; LCM(5, 7) = 35.
