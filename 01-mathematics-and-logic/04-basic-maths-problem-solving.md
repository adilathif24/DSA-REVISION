# Mathematical Problem Solving

This section extends number basics with powers, factorial properties, divisibility counting and combining mathematical logic with arrays.

## Problem 1: Calculate a power without **
**Input:** base = 2, exponent = 5 | **Output:** 32

~~~python
base = 2
exponent = 5
answer = 1
for _ in range(exponent):
    answer *= base
print(answer)
~~~

**Complexity:** O(exponent) time, O(1) space.

## Problem 2: Count trailing zeroes in N factorial
**Input:** n = 10 | **Output:** 2

Trailing zeroes come from factors of 10 = 2 × 5. Factorials contain more factors of 2 than 5, so count factors of 5.

~~~python
n = 10
count = 0
divisor = 5
while n // divisor > 0:
    count += n // divisor
    divisor *= 5
print(count)
~~~

**Dry run:** floor(10/5) = 2; floor(10/25) = 0. Total = 2.

**Complexity:** O(log₅ n) time, O(1) space.

## Problem 3: Count values from 1 to N divisible by K
**Input:** n = 20, k = 3 | **Output:** 6

~~~python
n = 20
k = 3
count = n // k
print(count)
~~~

The multiples are 3, 6, 9, 12, 15, 18.

**Complexity:** O(1) time, O(1) space.

## Problem 4: Find GCD of all array values
**Input:** [12, 18, 30] | **Output:** 6

~~~python
a = [12, 18, 30]
result = a[0]
for value in a[1:]:
    x, y = result, value
    while y != 0:
        x, y = y, x % y
    result = x
print(result)
~~~

**Complexity:** O(n log M), where n is the number of values and M is the largest value.

## Interview questions
1. Why do trailing zeroes in factorial depend on factors of 5?
2. Why does n // k count positive multiples of k up to n?
3. What is the difference between iterative power and fast exponentiation?
