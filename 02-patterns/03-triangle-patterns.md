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

## Practice
Change the loop ranges to print an inverted right-aligned triangle.
