# Arithmetic and Divisibility

## Operators used in problem solving

| Operator | Meaning | Example |
|---|---|---|
| `+` | Addition | `7 + 2 = 9` |
| `-` | Subtraction | `7 - 2 = 5` |
| `*` | Multiplication | `7 * 2 = 14` |
| `/` | True division | `7 / 2 = 3.5` |
| `//` | Floor division | `7 // 2 = 3` |
| `%` | Remainder | `7 % 2 = 1` |
| `**` | Power | `2 ** 3 = 8` |

## Core idea: divisibility

An integer `a` is divisible by a non-zero integer `b` when `a % b == 0`.

Example: 18 is divisible by 3 because `18 % 3 == 0`.

## Solved questions

### 1. Check whether a number is divisible by 5

**Input:** 35  
**Output:** Divisible by 5

```python
n = 35
if n % 5 == 0:
    print("Divisible by 5")
else:
    print("Not divisible by 5")
```

### 2. Check whether a number is divisible by both 3 and 5

**Input:** 30  
**Output:** Divisible by both

```python
n = 30
if n % 3 == 0 and n % 5 == 0:
    print("Divisible by both")
else:
    print("Not divisible by both")
```

### 3. Find the remainder when a is divided by b

**Input:** a = 17, b = 5  
**Output:** 2

```python
a = 17
b = 5
if b != 0:
    print(a % b)
else:
    print("Division by zero is not allowed")
```

### 4. Find the last digit of a positive integer

**Input:** 4826  
**Output:** 6

```python
n = 4826
last_digit = n % 10
print(last_digit)
```

### 5. Find the sum of the first n natural numbers

**Input:** n = 5  
**Output:** 15

**Formula:** `n * (n + 1) // 2`

```python
n = 5
total = n * (n + 1) // 2
print(total)
```

## Dry run: last digit

For `n = 4826`, `4826 % 10 = 6`. Modulo 10 gives the final decimal digit.

## Complexity

Each solved question uses a fixed number of arithmetic operations: O(1) time and O(1) auxiliary space.

## Interview questions

1. What is the difference between `/` and `//`?
2. Why does `n % 10` return the last digit?
3. What does `n % 2 == 0` tell us?
4. Why must division by zero be checked?
