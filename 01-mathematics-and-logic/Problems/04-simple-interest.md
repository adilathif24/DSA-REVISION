# Calculate Simple Interest

## Question
Calculate simple interest using principal (P), annual rate (R), and time in years (T).

Formula: `SI = (P * R * T) / 100`

**Example:** P = 2000, R = 5%, T = 3 years → 300.

## Python code
```python
principal = 2000
rate = 5
time = 3
simple_interest = (principal * rate * time) / 100
total_amount = principal + simple_interest
print(simple_interest)  # 300.0
print(total_amount)     # 2300.0
```

## Explanation
Multiply principal, rate and time, then divide by 100. Add the interest to principal to get the maturity amount.

**Complexity:** O(1) time and space.

## Practice
Calculate SI for P=5000, R=4, T=2. Answer: 400.
