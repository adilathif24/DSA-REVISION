# Find the Missing Number

## Question
An array contains distinct numbers from 1 to n with exactly one number missing. Find it.

**Input:** [1, 2, 4, 5], n = 5 → **Output:** 3

## Python code — sum formula
```python
a = [1, 2, 4, 5]
n = 5
expected_sum = n * (n + 1) // 2
actual_sum = 0

for value in a:
    actual_sum += value

print(expected_sum - actual_sum)  # 3
```

## Explanation
The sum of numbers 1 through n is n(n+1)/2. Subtract the array's sum to get the missing value.

**Complexity:** O(n) time, O(1) extra space.

## Assumptions and edge cases
Exactly one value is missing, all present values are distinct and within 1..n. For [2], n=2 → 1.
