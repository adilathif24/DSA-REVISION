# Leap year

## Question
Check whether 2024 is a leap year.

**Input:** `2024`  
**Output:** `True`

## Python solution
```python
year = 2024
leap = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
print(leap)
```

## Logic and dry run
Divisible by 4 qualifies unless divisible by 100; divisible by 400 qualifies again. 2024 is divisible by 4, not 100.

## Complexity
- Time: O(1)
- Auxiliary space: O(1)

## Practice
Change the input and predict the result before running the code. Check boundary cases such as zero, one, duplicates or an empty array where applicable.
