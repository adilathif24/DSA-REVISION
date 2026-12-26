# Second-Smallest Distinct Element

## Question
Find the second-smallest distinct value. If it does not exist, report that clearly.

**Input:** [10, 25, 7, 40, 15] → **Output:** 10

## Python code — one pass
```python
a = [10, 25, 7, 40, 15]
smallest = None
second_smallest = None

for value in a:
    if smallest is None or value < smallest:
        second_smallest = smallest
        smallest = value
    elif value != smallest and (second_smallest is None or value < second_smallest):
        second_smallest = value

print(second_smallest)  # 10
```

## Explanation
Track the smallest and second-smallest distinct values. When a new smallest appears, the old smallest becomes second-smallest. Otherwise, update second-smallest only when the value is distinct and smaller than its current value.

**Complexity:** O(n) time, O(1) extra space.

## Edge cases
- [4, 4, 4] → None
- [9] → None
- [-5, -2, -8] → -5
