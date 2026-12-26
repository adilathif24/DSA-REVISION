# Find missing number

## Question
An array contains distinct integers from 0 to n, with exactly one missing.

**Example:** [3, 0, 1] → 2

## Python code
```python
def missing_number(a):
    n = len(a)
    return n * (n + 1) // 2 - sum(a)

print(missing_number([3, 0, 1]))
```

## Explanation
Subtract the actual sum from the expected sum of 0 through n. Assumes exactly one missing and no duplicates.

**Time:** O(n)  
**Auxiliary space:** O(1)
