# Armstrong number

## Question
Check whether 153 equals the sum of its digits raised to the number of digits.

**Input:** `153`  
**Output:** `True`

## Python solution
```python
n = 153
power = len(str(n))
temp = n
total = 0
while temp > 0:
    digit = temp % 10
    total += digit ** power
    temp //= 10
print(total == n)
```

## Logic and dry run
153 has three digits: 1³ + 5³ + 3³ = 153. Keep the original number unchanged. Assumes n >= 0.

## Complexity
- Time: O(d) digit iterations
- Auxiliary space: O(d) for str(n)

## Practice
Change the input and predict the result before running the code. Check boundary cases such as zero, one, duplicates or an empty array where applicable.
