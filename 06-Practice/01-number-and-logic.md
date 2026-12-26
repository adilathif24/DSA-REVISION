# Number and Logic Revision — Worked Set

## 1. Even or odd
```python
n = 17
print("Even" if n % 2 == 0 else "Odd")  # Odd
```
A remainder of zero after division by 2 means even. O(1).

## 2. Positive, negative or zero
```python
n = -8
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")
```
O(1).

## 3. Smallest of three
```python
a, b, c = 8, 3, 5
smallest = a
if b < smallest:
    smallest = b
if c < smallest:
    smallest = c
print(smallest)  # 3
```
O(1).

## 4. Sum of first n natural numbers
```python
n = 5
total = 0
for value in range(1, n + 1):
    total += value
print(total)  # 15
```
O(n) time, O(1) space. Formula alternative: n(n+1)/2.

## 5. Divisible by 3 and 5
```python
n = 30
if n % 15 == 0:
    print("Divisible by both")
elif n % 3 == 0:
    print("Divisible by 3 only")
elif n % 5 == 0:
    print("Divisible by 5 only")
else:
    print("Neither")
```
Check both first so 30 is not classified as only divisible by 3.
