# Conditional Logic Practice

Conditions let a program choose which path to execute. Comparisons produce Boolean values; and, or, and not combine conditions.

## 1. Even or odd
**Question:** Given an integer, print whether it is even or odd.  
**Example:** Input: 14 → Output: Even

~~~python
n = 14
if n % 2 == 0:
    print("Even")
else:
    print("Odd")
~~~

A number divisible by 2 has remainder 0.

## 2. Smallest of three numbers
**Question:** Find the smallest among three integers.  
**Example:** Input: 12, 5, 9 → Output: 5

~~~python
a, b, c = 12, 5, 9
if a <= b and a <= c:
    print(a)
elif b <= a and b <= c:
    print(b)
else:
    print(c)
~~~

Using <= handles equal values too.

## 3. Positive, negative or zero
**Question:** Classify an integer.  
**Example:** Input: -7 → Output: Negative

~~~python
n = -7
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")
~~~

## 4. Leap year
**Question:** Determine whether a year is a leap year.  
**Example:** Input: 2024 → Output: Leap year

~~~python
year = 2024
if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("Not a leap year")
elif year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")
~~~

Check divisibility by 400 first, then 100, then 4.

## Complexity
Each solution performs a fixed number of checks: O(1) time and O(1) auxiliary space.

## Interview checks
- Why use modulo for even/odd?
- Why must the leap-year check for 400 come before 100?
- What happens when two or three numbers are equal?
