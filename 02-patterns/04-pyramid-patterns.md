# Pyramid Patterns

## Full pyramid
```python
n = 4
for row in range(1, n + 1):
    for space in range(n - row):
        print(" ", end="")
    for star in range(2 * row - 1):
        print("*", end="")
    print()
```
Output:
```text
   *
  ***
 *****
*******
```

## Inverted pyramid
```python
n = 4
for row in range(n, 0, -1):
    for space in range(n - row):
        print(" ", end="")
    for star in range(2 * row - 1):
        print("*", end="")
    print()
```

For row r: spaces = n-r; stars = 2r-1. Time O(n²), extra space O(1).

## Practice
Combine a pyramid and inverted pyramid to make a diamond, avoiding a duplicate middle row.
