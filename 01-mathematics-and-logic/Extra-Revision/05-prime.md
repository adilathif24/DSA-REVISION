# Prime number

## Question
Check whether 29 is prime.

**Input:** `29`  
**Output:** `True`

## Python solution
```python
n = 29
prime = n >= 2
i = 2
while i * i <= n:
    if n % i == 0:
        prime = False
        break
    i += 1
print(prime)
```

## Logic and dry run
Only test divisors up to the square root: any larger factor has a smaller partner. 29 is not divisible by 2, 3, 4 or 5.

## Complexity
- Time: O(sqrt(n))
- Auxiliary space: O(1)

## Practice
Change the input and predict the result before running the code. Check boundary cases such as zero, one, duplicates or an empty array where applicable.
