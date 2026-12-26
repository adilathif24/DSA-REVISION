# Second largest distinct

## Question
Find the second largest distinct value without sorting.

**Input:** `[10, 25, 7, 40, 15]`  
**Output:** `25`

## Python solution
```python
a = [10, 25, 7, 40, 15]
first = second = None
for x in a:
    if first is None or x > first:
        second, first = first, x
    elif x != first and (second is None or x > second):
        second = x
print(second)
```

## Logic and dry run
Maintain the largest and second-largest distinct values. On seeing 40, 25 becomes second. Duplicate largest values are ignored. None means fewer than two distinct values.

## Complexity
- Time: O(n)
- Auxiliary space: O(1)

## Practice
Change the input and predict the result before running the code. Check boundary cases such as zero, one, duplicates or an empty array where applicable.
