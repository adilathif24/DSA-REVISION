# XOR Basics and XOR Swap

## XOR truth table

| A | B | A XOR B |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Properties: x ^ 0 = x; x ^ x = 0; XOR is commutative and associative.

## XOR swap
```python
a = 5
b = 9
a = a ^ b
b = a ^ b
a = a ^ b
print(a, b)  # 9 5
```

Python tuple swap (`a, b = b, a`) is clearer in everyday code. XOR swap is included to teach bitwise logic.

**Complexity:** O(1) time, O(1) space.

## Practice answers
5 ^ 3 = 6; 7 ^ 7 = 0.
