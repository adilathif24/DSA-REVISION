# Count and sum digits

## Question
Given 5072, count its digits and calculate their sum.

**Input:** `5072`  
**Output:** `4 digits, sum 14`

## Python solution
```python
n = abs(5072)
count = 1 if n == 0 else 0
total = 0
while n > 0:
    digit = n % 10
    total += digit
    count += 1
    n //= 10
print(count, total)
```

## Logic and dry run
Modulo 10 extracts the last digit; integer division removes it. Trace: 5072 → 507 → 50 → 5 → 0. Digits: 2, 7, 0, 5.

## Complexity
- Time: O(d)
- Auxiliary space: O(1)

## Practice
Change the input and predict the result before running the code. Check boundary cases such as zero, one, duplicates or an empty array where applicable.
