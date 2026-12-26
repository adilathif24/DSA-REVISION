# Smallest of Three Numbers

## Question
Find the smallest among three numbers.

**Input:** 12, 5, 9 → **Output:** 5.

## Python code
```python
a, b, c = 12, 5, 9
if a <= b and a <= c:
    smallest = a
elif b <= a and b <= c:
    smallest = b
else:
    smallest = c
print(smallest)  # 5
```

## Explanation
Compare each candidate against the other two. The `<=` operator also handles equal values.

**Complexity:** O(1) time and O(1) space.

## Practice answers
- 4, 4, 7 → 4
- -2, 0, -5 → -5
