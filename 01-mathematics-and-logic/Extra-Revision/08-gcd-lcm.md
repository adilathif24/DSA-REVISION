# GCD and LCM

## Question
Find the GCD and LCM of 12 and 18.

**Input:** `12, 18`  
**Output:** `6, 36`

## Python solution
```python
a, b = 12, 18
x, y = a, b
while b:
    a, b = b, a % b
gcd = a
lcm = abs(x * y) // gcd if gcd else 0
print(gcd, lcm)
```

## Logic and dry run
Euclid: (12,18) → (18,12) → (12,6) → (6,0). GCD is 6. LCM = |12 × 18| / 6. Assumes non-negative inputs.

## Complexity
- Time: O(log(min(a,b))) for positive inputs
- Auxiliary space: O(1)

## Practice
Change the input and predict the result before running the code. Check boundary cases such as zero, one, duplicates or an empty array where applicable.
