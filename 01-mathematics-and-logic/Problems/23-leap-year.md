# Check leap year

## Question
Given a Gregorian year, determine whether it is a leap year.

**Example:** 2000 → True; 1900 → False; 2024 → True

## Python code
```python
def is_leap(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

print(is_leap(2000))
```

## Explanation
Check divisibility by 400 first; other century years are excluded. For other years, divisibility by 4 is enough.

**Time:** O(1)  
**Auxiliary space:** O(1)
