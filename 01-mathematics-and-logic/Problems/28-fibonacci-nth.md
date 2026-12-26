# Find nth Fibonacci number

## Question
Return F(n) with F(0)=0 and F(1)=1.

**Example:** n=7 → 13

## Python code
```python
def fibonacci(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

print(fibonacci(7))
```

## Explanation
Each iteration advances one pair of consecutive Fibonacci values. After n iterations a is F(n).

**Time:** O(n) arithmetic operations  
**Auxiliary space:** O(1) auxiliary integer variables
