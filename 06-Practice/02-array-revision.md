# Array Revision — Worked Set

## 1. Print all elements
```python
a = [10, 20, 30]
for value in a:
    print(value)
```
O(n) time, O(1) extra space.

## 2. Count a target
```python
a = [2, 3, 2, 4, 2]
target = 2
count = 0
for value in a:
    if value == target:
        count += 1
print(count)  # 3
```
O(n) time, O(1) space.

## 3. Missing number from 1..n
```python
a = [1, 2, 4, 5]
n = 5
expected = n * (n + 1) // 2
actual = 0
for value in a:
    actual += value
print(expected - actual)  # 3
```
O(n) time, O(1) space. Assumption: exactly one missing number, no duplicates.

## 4. Second-largest distinct
```python
a = [10, 25, 7, 40, 15]
largest = None
second = None
for value in a:
    if largest is None or value > largest:
        second = largest
        largest = value
    elif value != largest and (second is None or value > second):
        second = value
print(second)  # 25
```
O(n) time, O(1) space.

## 5. Pair sum — return indices
```python
a = [2, 7, 11, 15]
target = 9
seen = {}
answer = None
for i, value in enumerate(a):
    needed = target - value
    if needed in seen:
        answer = [seen[needed], i]
        break
    seen[value] = i
print(answer)  # [0, 1]
```
O(n) average time, O(n) space.
