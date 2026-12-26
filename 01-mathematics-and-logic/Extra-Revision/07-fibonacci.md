# Fibonacci series

## Question
Print the first seven Fibonacci numbers.

**Input:** `7`  
**Output:** `0 1 1 2 3 5 8`

## Python solution
```python
n = 7
a, b = 0, 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b
```

## Logic and dry run
Start with 0 and 1. Each iteration prints a and moves the pair to the next two values.

## Complexity
- Time: O(n)
- Auxiliary space: O(1)

## Practice
Change the input and predict the result before running the code. Check boundary cases such as zero, one, duplicates or an empty array where applicable.
