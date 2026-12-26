# Programming, Data Types, Operators and Logic Foundations

## 1. Variables

A variable is a name that refers to a value.

```python
age = 23
name = "Adil"
height = 5.11
is_learning_dsa = True
print(age, name, height, is_learning_dsa)
```

## 2. Common data types

| Type | Example | Meaning |
|---|---|---|
| int | `25` | Whole number |
| float | `3.14` | Decimal number |
| str | `"Python"` | Text |
| bool | `True` | True/False |
| list | `[1, 2, 3]` | Ordered, mutable collection |
| tuple | `(1, 2)` | Ordered, immutable collection |
| set | `{1, 2, 3}` | Unique values |
| dict | `{"a": 1}` | Key-value pairs |

```python
number = 10
price = 19.5
language = "Python"
active = True
print(type(number))    # <class 'int'>
print(type(price))     # <class 'float'>
print(type(language))  # <class 'str'>
print(type(active))    # <class 'bool'>
```

## 3. Input and type conversion

`input()` returns text. Convert it when numeric calculation is required.

```python
# Example input: 12
n = int(input("Enter a number: "))
print(n * 2)
```

## 4. Operators

```python
a = 10
b = 3
print(a + b)   # 13 addition
print(a - b)   # 7 subtraction
print(a * b)   # 30 multiplication
print(a / b)   # 3.333... true division
print(a // b)  # 3 floor division
print(a % b)   # 1 remainder
print(a ** b)  # 1000 exponentiation
print(a > b)   # True comparison
print(a == b)  # False equality
print(a > 5 and b < 5)  # True logical AND
```

## 5. Modulo and integer division in DSA

For a positive integer:
- `n % 10` extracts its last digit.
- `n // 10` removes its last digit.
- `n % 2 == 0` checks whether it is even.

```python
n = 482
print(n % 10)   # 2
print(n // 10)  # 48
```

## 6. Problem-solving workflow

1. Understand the question and constraints.
2. Identify input, output and expected result.
3. Manually solve a small example.
4. Write the logic in plain language.
5. Convert the logic into code.
6. Dry-run every iteration.
7. Test normal, boundary and empty/small inputs.
8. Analyze time and auxiliary space.

## Practice
1. Store your age in a variable and print its type.
2. Read two integers and print their sum.
3. For n=735, print the last digit and the number after removing the last digit.
