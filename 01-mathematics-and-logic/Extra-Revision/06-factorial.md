# Factorial

## Question
Find 5! using a loop.

**Input:** `5`  
**Output:** `120`

## Python solution
```python
n = 5
fact = 1
for i in range(1, n + 1):
    fact *= i
print(fact)
```

## Logic and dry run
Multiply 1 through 5: 1 → 2 → 6 → 24 → 120. 0! is 1; negative inputs are not supported.

## Complexity
- Time: O(n)
- Auxiliary space: O(1)

## Practice
Change the input and predict the result before running the code. Check boundary cases such as zero, one, duplicates or an empty array where applicable.
