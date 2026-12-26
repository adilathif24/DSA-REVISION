# Swap Two Numbers

## Question
Swap the values of two variables.

**Example:** Before: `a = 5, b = 9`; after: `a = 9, b = 5`.

## Method 1 — temporary variable
```python
a = 5
b = 9
temp = a
a = b
b = temp
print(a, b)  # 9 5
```

## Method 2 — Python tuple assignment
```python
a = 5
b = 9
a, b = b, a
print(a, b)  # 9 5
```

## Explanation
The temporary variable keeps the old value of `a` safe while values are reassigned. Tuple assignment performs the swap directly in Python.

**Complexity:** O(1) time and O(1) extra space.

## Practice
Swap three variables in a cycle: a gets b, b gets c, c gets a.
