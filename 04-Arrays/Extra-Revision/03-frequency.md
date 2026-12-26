# Frequency of array elements

## Question
Count occurrences of each number.

**Input:** `[1, 2, 2, 3, 1]`  
**Output:** `{1: 2, 2: 2, 3: 1}`

## Python solution
```python
a = [1, 2, 2, 3, 1]
freq = {}
for x in a:
    freq[x] = freq.get(x, 0) + 1
print(freq)
```

## Logic and dry run
Use each value as a dictionary key. First occurrence starts at 0, then increments. Trace: {1:1} → {1:1,2:1} → {1:1,2:2} → {1:1,2:2,3:1} → final.

## Complexity
- Time: O(n) average
- Auxiliary space: O(k) distinct values

## Practice
Change the input and predict the result before running the code. Check boundary cases such as zero, one, duplicates or an empty array where applicable.
