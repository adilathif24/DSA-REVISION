# Operator Precedence

## Key order (high to low)
1. Parentheses
2. Exponentiation **
3. Unary + and -
4. *, /, //, %
5. + and -
6. Comparisons
7. not, and, or

## Examples
```python
print(2 + 3 * 4)        # 14
print((2 + 3) * 4)      # 20
print(2 ** 3 ** 2)      # 512 (right associative)
print(10 // 3 + 2)      # 5
print(5 > 2 and 8 < 10) # True
```

## Explanation
Multiplication happens before addition. Parentheses override normal precedence. Exponentiation groups from right to left.

## Practice answers
- 4 + 2 * 3 = 10
- (4 + 2) * 3 = 18
- 20 % 6 + 2 = 4
