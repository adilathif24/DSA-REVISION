# Number Patterns

## Repeated row number
```python
for row in range(1, 5):
    for col in range(row):
        print(row, end=" ")
    print()
```
Output: 1 / 2 2 / 3 3 3 / 4 4 4 4.

## Increasing values in each row
```python
for row in range(1, 5):
    for number in range(1, row + 1):
        print(number, end=" ")
    print()
```
Output: 1 / 1 2 / 1 2 3 / 1 2 3 4.

## Continuous number triangle
```python
number = 1
for row in range(1, 5):
    for col in range(row):
        print(number, end=" ")
        number += 1
    print()
```
Output: 1 / 2 3 / 4 5 6 / 7 8 9 10.

Choose whether the printed value depends on the row, column, or a counter continuing across rows. Time O(n²), extra space O(1).
