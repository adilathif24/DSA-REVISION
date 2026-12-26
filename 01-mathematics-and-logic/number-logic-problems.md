# Number Logic — Solved Problems

These problems teach how to process one digit at a time.

## Two operations to remember

- `n % 10` extracts the last digit.
- `n // 10` removes the last digit.

Example: when `n = 4826`, `n % 10` is 6 and `n // 10` is 482.

## 1. Count digits

**Question:** Count the digits in a positive integer.  
**Input:** 4826  
**Output:** 4

```python
n = 4826
count = 0

if n == 0:
    count = 1
else:
    while n > 0:
        count += 1
        n //= 10

print(count)
```

**Dry run:** 4826 → 482 → 48 → 4 → 0. The loop runs four times.

## 2. Sum digits

**Question:** Add all digits of a number.  
**Input:** 4826  
**Output:** 20

```python
n = 4826
total = 0

while n > 0:
    digit = n % 10
    total += digit
    n //= 10

print(total)
```

**Dry run:** 0 + 6 + 2 + 8 + 4 = 20.

## 3. Multiply digits

**Question:** Multiply all digits of a number.  
**Input:** 234  
**Output:** 24

```python
n = 234
product = 1

while n > 0:
    digit = n % 10
    product *= digit
    n //= 10

print(product)
```

**Dry run:** 1 × 4 × 3 × 2 = 24. Start product at 1 because 1 is the identity for multiplication.

## 4. Reverse a number

**Question:** Reverse the digits of a number.  
**Input:** 1234  
**Output:** 4321

```python
n = 1234
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n //= 10

print(reverse)
```

**Dry run:** reverse becomes 4, then 43, then 432, then 4321.

## 5. Check numeric palindrome

**Question:** Check whether a number reads the same forward and backward.  
**Input:** 1221  
**Output:** Palindrome

```python
n = 1221
original = n
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n //= 10

if original == reverse:
    print("Palindrome")
else:
    print("Not palindrome")
```

**Explanation:** Keep the original value, build the reverse, and compare both numbers.

## 6. Check Armstrong number

**Question:** A number is Armstrong when the sum of each digit raised to the number of digits equals the original number.  
**Input:** 153  
**Output:** Armstrong, because 1³ + 5³ + 3³ = 153.

```python
n = 153
original = n
power = len(str(n))
total = 0

while n > 0:
    digit = n % 10
    total += digit ** power
    n //= 10

if total == original:
    print("Armstrong")
else:
    print("Not Armstrong")
```

## 7. Find the largest digit

**Question:** Find the greatest digit in a number.  
**Input:** 5832  
**Output:** 8

```python
n = 5832
largest = 0

while n > 0:
    digit = n % 10
    if digit > largest:
        largest = digit
    n //= 10

print(largest)
```

## 8. Count even and odd digits

**Question:** Count even digits and odd digits separately.  
**Input:** 48261  
**Output:** Even = 3, Odd = 2

```python
n = 48261
even = 0
odd = 0

while n > 0:
    digit = n % 10
    if digit % 2 == 0:
        even += 1
    else:
        odd += 1
    n //= 10

print("Even:", even)
print("Odd:", odd)
```

## Complexity

For a number with d digits, these loops take O(d) time and O(1) auxiliary space.

## Interview questions and answers

**Q1. Why use modulo 10?**  
It returns the last digit in base 10.

**Q2. Why use floor division by 10?**  
It removes the last digit so the next digit can be processed.

**Q3. Why save the original number for palindrome and Armstrong checks?**  
The working number is reduced to zero during digit processing, so the original is needed for comparison.

**Q4. Why initialize sum with 0 and product with 1?**  
Zero is the identity for addition; one is the identity for multiplication.

## More practice — with answers to be added as each concept is taught

- Count the number of zeros in a number.
- Find the smallest digit.
- Count digits greater than 5.
- Check whether a number is a strong number.
