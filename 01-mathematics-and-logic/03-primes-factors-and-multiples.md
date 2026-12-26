# Primes, Factors, GCD and LCM

## Definitions
- **Prime:** Integer greater than 1 with exactly two positive factors.
- **Composite:** Integer greater than 1 with more than two positive factors.
- **GCD:** Greatest positive divisor shared by two integers.
- **LCM:** Smallest positive common multiple.

1 is neither prime nor composite. 2 is the only even prime.

## Problem 1: Check whether a number is prime
**Input:** 17 | **Output:** Prime

~~~python
n = 17
if n <= 1:
    print("Not prime")
else:
    is_prime = True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break
    if is_prime:
        print("Prime")
    else:
        print("Not prime")
~~~

Only test divisors up to the square root: if n has a factor larger than its square root, it must have a matching smaller factor.

## Problem 2: Print all factors
**Input:** 12 | **Output:** 1 2 3 4 6 12

~~~python
n = 12
for i in range(1, n + 1):
    if n % i == 0:
        print(i, end=" ")
~~~

## Problem 3: Find GCD using Euclidean algorithm
**Input:** a = 48, b = 18 | **Output:** 6

~~~python
a = 48
b = 18
while b != 0:
    a, b = b, a % b
print(a)
~~~

## Problem 4: Find LCM
For positive a and b, LCM(a,b) = (a // GCD(a,b)) * b.

**Input:** a = 12, b = 18 | **Output:** 36

~~~python
a = 12
b = 18
x, y = a, b
while y != 0:
    x, y = y, x % y
gcd = x
lcm = (a // gcd) * b
print(lcm)
~~~

## Complexity
- Prime check: O(√n) time, O(1) space.
- Factor listing: O(n) time, O(1) extra space.
- Euclidean GCD: O(log(min(a,b))) time, O(1) space.

## Interview questions
1. Why does prime checking stop at square root?
2. Why is 1 not a prime number?
3. Explain the Euclidean algorithm.
4. How are GCD and LCM related?
