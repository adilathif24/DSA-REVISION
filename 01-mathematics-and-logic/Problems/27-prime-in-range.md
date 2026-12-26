# List primes in a range

## Question
Print all primes between 2 and 30 inclusive.

**Example:** 2 3 5 7 11 13 17 19 23 29

## Python code
```python
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

for n in range(2, 31):
    if is_prime(n):
        print(n, end=" ")
```

## Explanation
For each candidate, test divisors only up to its square root. A composite number has a factor at or below that limit.

**Time:** O(R sqrt(H)) for R candidates up to H  
**Auxiliary space:** O(1)
