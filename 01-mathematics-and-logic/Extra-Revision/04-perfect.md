# Perfect number

## Question
Check whether 28 equals the sum of its positive proper divisors.

**Input:** `28`  
**Output:** `True`

## Python solution
```python
n = 28
total = 0
for i in range(1, n // 2 + 1):
    if n % i == 0:
        total += i
print(n > 1 and total == n)
```

## Logic and dry run
Proper divisors exclude n itself. For 28: 1 + 2 + 4 + 7 + 14 = 28.

## Complexity
- Time: O(n)
- Auxiliary space: O(1)

## Practice
Change the input and predict the result before running the code. Check boundary cases such as zero, one, duplicates or an empty array where applicable.
