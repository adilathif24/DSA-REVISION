# Calculate simple interest

## Question
Calculate interest on principal P at annual percentage rate R for T years.

**Example:** P=1000, R=5, T=2 → 100

## Python code
```python
principal = 1000
rate = 5
years = 2
interest = principal * rate * years / 100
print(interest)
```

## Explanation
Multiply principal, annual percentage rate and years, then divide by 100. This is simple, not compound, interest.

**Time:** O(1)  
**Auxiliary space:** O(1)
