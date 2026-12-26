# Factorial of a Number

## Question
The factorial of n is the product of all positive integers from 1 through n. By definition, 0! = 1.

## Python code
```python
n = 5
factorial = 1

if n < 0:
    print("Factorial is not defined for negative integers")
else:
    for i in range(1, n + 1):
        factorial *= i
    print(factorial)  # 120
```

## Explanation
Start with 1 and multiply by each integer from 1 to n. For n=0, the loop does not run, so the result remains 1.

**Complexity:** O(n) time, O(1) space.

## Practice
3! = 6; 0! = 1; 6! = 720.
