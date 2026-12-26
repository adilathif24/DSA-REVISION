# Reverse and palindrome number

## Question
Reverse 1221 and check whether it equals the original.

**Input:** `1221`  
**Output:** `1221, True`

## Python solution
```python
n = 1221
original = n
reverse = 0
while n > 0:
    reverse = reverse * 10 + n % 10
    n //= 10
print(reverse)
print(reverse == original)
```

## Logic and dry run
Build the reverse by shifting existing digits left one decimal place. Reverse progresses 0 → 1 → 12 → 122 → 1221. This version assumes a non-negative integer.

## Complexity
- Time: O(d)
- Auxiliary space: O(1)

## Practice
Change the input and predict the result before running the code. Check boundary cases such as zero, one, duplicates or an empty array where applicable.
