# Triangle Patterns

## Right-aligned star triangle
```python
n = 4
for row in range(1, n + 1):
    for space in range(n - row):
        print(" ", end=" ")
    for star in range(row):
        print("*", end=" ")
    print()
```

Output:
```text
      *
    * *
  * * *
* * * *
```

Each row prints n-row leading spaces, then row stars. Time O(n²), extra space O(1).

## Practice with solution — inverted right-aligned triangle
```python
n = 4
for row in range(n, 0, -1):
    for space in range(n - row):
        print(" ", end=" ")
    for star in range(row):
        print("*", end=" ")
    print()
```

Output:
```text
* * * *
  * * *
    * *
      *
```

The star count decreases while the leading-space count increases.
