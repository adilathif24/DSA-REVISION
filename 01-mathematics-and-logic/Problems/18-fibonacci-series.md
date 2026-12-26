# Fibonacci Series

## Question
Print the first n Fibonacci numbers. The sequence begins 0, 1; each next value is the sum of the previous two.

## Python code
```python
n = 7
a = 0
b = 1

for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
# 0 1 1 2 3 5 8
```

## Explanation
Keep the last two values. Print the first, then shift the pair forward: the old second value becomes first, and their sum becomes second.

**Complexity:** O(n) time, O(1) extra space.

## Practice
For n=5, output: 0 1 1 2 3. For n=1, output: 0.
