# Swap without a temporary variable

## Question
Swap two integer values without a third variable.

**Example:** a=10, b=20 → a=20, b=10

## Python code
```python
a, b = 10, 20
a, b = b, a
print(a, b)
```

## Explanation
Python evaluates the right-hand side before assigning both values. XOR swap is a separate bitwise exercise.

**Time:** O(1)  
**Auxiliary space:** O(1)
