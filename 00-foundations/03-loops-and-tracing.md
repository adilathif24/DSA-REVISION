# Loops and Tracing

A loop repeats a block of code. Use a for loop when iterating over a sequence or known range; use a while loop when repetition depends on a condition.

## 1. Print numbers from 1 to 5
**Question:** Print integers from 1 through 5.

~~~python
for i in range(1, 6):
    print(i)
~~~

**Dry run:** i takes 1, 2, 3, 4, 5. The stop value 6 is excluded by range.

## 2. Sum numbers from 1 to N
**Question:** Calculate 1 + 2 + ... + N.  
**Input:** N = 5 | **Output:** 15

~~~python
n = 5
total = 0
for i in range(1, n + 1):
    total += i
print(total)
~~~

**Dry run:** total becomes 1 → 3 → 6 → 10 → 15.

## 3. Count digits with a while loop
**Question:** Count digits in a positive integer.

~~~python
n = 482
count = 0
while n > 0:
    count += 1
    n //= 10
print(count)
~~~

**Complexity:** O(n) for printing/summing N values; O(d) for digit loops, where d is the number of digits. Auxiliary space O(1).

## Common mistakes
- Off-by-one errors in range endpoints.
- Infinite while loops when the condition variable is never updated.
- Updating an accumulator in the wrong place.
- Forgetting special cases such as input zero.

## Pattern-thinking practice
1. Print a row of 5 stars.
2. Print a 3 × 4 rectangle of stars.
3. Print a right triangle of stars.
4. Print numbers 1 through row number in each row.
