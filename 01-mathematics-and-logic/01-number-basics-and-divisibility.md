# Number Basics and Divisibility

## Core definitions
- **Integer:** Whole number including negatives and zero.
- **Even:** Divisible by 2.
- **Odd:** Not divisible by 2.
- **Factor:** A number that divides another number exactly.
- **Multiple:** Result of multiplying a number by an integer.
- **Divisibility:** a divides b when b % a == 0 and a is non-zero.

## Python operators
| Operator | Meaning | Example |
|---|---|---|
| % | Remainder | 27 % 10 = 7 |
| // | Floor division | 27 // 10 = 2 |
| ** | Exponentiation | 2 ** 3 = 8 |

## Solved problem 1: Check divisibility by 5
**Input:** 35 | **Output:** Divisible by 5

~~~python
n = 35
if n % 5 == 0:
    print("Divisible by 5")
else:
    print("Not divisible by 5")
~~~

## Solved problem 2: Check divisibility by both 3 and 5
**Input:** 30 | **Output:** Divisible by both

~~~python
n = 30
if n % 3 == 0 and n % 5 == 0:
    print("Divisible by both")
else:
    print("Not divisible by both")
~~~

## Solved problem 3: Find the remainder
**Input:** a = 17, b = 5 | **Output:** 2

~~~python
a = 17
b = 5
if b != 0:
    print(a % b)
else:
    print("Division by zero is not allowed")
~~~

## Solved problem 4: Find the last digit
**Input:** 4826 | **Output:** 6

~~~python
n = 4826
last_digit = n % 10
print(last_digit)
~~~

## Solved problem 5: Sum of first N natural numbers
**Input:** N = 5 | **Output:** 15

~~~python
n = 5
total = n * (n + 1) // 2
print(total)
~~~

**Complexity:** Each example performs a fixed number of arithmetic operations: O(1) time and O(1) auxiliary space.

## Interview questions
1. Difference between / and //?
2. Why does n % 10 return the last digit?
3. What does n % 2 == 0 tell us?
4. Why must division by zero be checked?
