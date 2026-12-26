# Swap using XOR

## Question
Swap two integers without a temporary variable.

**Input:** `5, 9`  
**Output:** `9, 5`

## Python solution
```python
a, b = 5, 9
a = a ^ b
b = a ^ b
a = a ^ b
print(a, b)
```

## Logic and dry run
XOR cancels equal bits: x ^ x = 0 and x ^ 0 = x. After the first line a contains original a XOR b; the second restores original a into b; the third restores original b into a.

## Complexity
- Time: O(1) for fixed-width integers
- Auxiliary space: O(1)

## Practice
Change the input and predict the result before running the code. Check boundary cases such as zero, one, duplicates or an empty array where applicable.
