# Check Prime Number

## Question
A prime number is an integer greater than 1 with exactly two positive factors: 1 and itself.

## Python code
```python
n = 29
is_prime = n > 1

i = 2
while i * i <= n and is_prime:
    if n % i == 0:
        is_prime = False
    i += 1

print(is_prime)  # True
```

## Explanation
Numbers below 2 are not prime. If n has a factor larger than its square root, it must also have a matching factor smaller than the square root. So checking up to √n is sufficient.

**Complexity:** O(√n) time, O(1) space.

## Practice
2 → True; 1 → False; 21 → False; 97 → True.
