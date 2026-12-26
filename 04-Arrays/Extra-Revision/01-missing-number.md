# Missing number

## Question
An array contains distinct integers from 0 to n with one missing. Find it.

**Input:** `[3, 0, 1]`  
**Output:** `2`

## Python solution
```python
a = [3, 0, 1]
n = len(a)
missing = n * (n + 1) // 2
for value in a:
    missing -= value
print(missing)
```

## Logic and dry run
Expected sum is 0+1+2+3=6. Subtract 3, 0, 1 to leave 2. Assumes exactly one missing and no duplicates.

## Complexity
- Time: O(n)
- Auxiliary space: O(1)

## Practice
Change the input and predict the result before running the code. Check boundary cases such as zero, one, duplicates or an empty array where applicable.
