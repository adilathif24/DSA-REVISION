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

## Practice with solution — diamond
```python
n = 4
for row in range(1, n + 1):
    print(" " * (n - row) + "*" * (2 * row - 1))
for row in range(n - 1, 0, -1):
    print(" " * (n - row) + "*" * (2 * row - 1))
```

Output:
```text
   *
  ***
 *****
*******
 *****
  ***
   *
```

For row r: spaces = n-r; stars = 2r-1. The second loop starts at n-1 to avoid printing the middle row twice. Time O(n²); output storage aside, extra space O(n).
