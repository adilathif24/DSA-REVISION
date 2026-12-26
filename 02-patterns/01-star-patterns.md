# Star Patterns

## Solid square
```python
for row in range(4):
    for col in range(4):
        print("*", end=" ")
    print()
```
Output:
```text
* * * *
* * * *
* * * *
* * * *
```

## Increasing triangle
```python
for row in range(1, 5):
    for col in range(row):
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

## Inverted triangle
```python
for row in range(4, 0, -1):
    for col in range(row):
        print("*", end=" ")
    print()
```

The outer loop controls rows; the inner loop controls symbols in that row. For n rows, time is O(n²), extra space O(1).
