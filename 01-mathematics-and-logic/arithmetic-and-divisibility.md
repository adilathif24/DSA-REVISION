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
| `**` | Exponentiation | `2 ** 3 = 8` |

## Divisibility

An integer a is divisible by a non-zero integer b when `a % b == 0`.

**Example:** 18 is divisible by 3 because `18 % 3 == 0`.

## Questions

1. Check whether a number is divisible by 5.
2. Check whether a number is divisible by both 3 and 5.
3. Find the remainder when a is divided by b.
4. Find the last digit of a positive integer.
5. Find the sum of the first n natural numbers.

## Reference example — divisibility by both 3 and 5

```python
n = 30
if n % 3 == 0 and n % 5 == 0:
    print("Divisible by both")
else:
    print("Not divisible by both")
```

## Complexity

The arithmetic and condition checks above use **O(1) time** and **O(1) auxiliary space** for fixed-size integers under the usual interview model.
