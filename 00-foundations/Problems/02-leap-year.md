# Leap Year

## Rule
A year is a leap year if it is divisible by 400, or divisible by 4 but not by 100.

## Code
```python
year = 2024
if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("Not a leap year")
elif year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")
```

## Explanation
Century years need the 400 rule: 1900 is not leap, but 2000 is leap. 2024 is divisible by 4 and not by 100.

**Complexity:** O(1) time and space.

## Practice
2024 → Leap; 1900 → Not leap; 2000 → Leap; 2025 → Not leap.
