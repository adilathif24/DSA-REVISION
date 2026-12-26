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

## Pattern printing — solved examples

### 4. Print a row of 5 stars
**Output:** ***** 

~~~python
for col in range(5):
    print("*", end="")
print()
~~~

### 5. Print a 3 × 4 rectangle
**Output:**
~~~~text
****
****
****
~~~~

~~~python
for row in range(3):
    for col in range(4):
        print("*", end="")
    print()
~~~

### 6. Print a right triangle
**Output:**
~~~~text
*
**
***
****
~~~~

~~~python
for row in range(1, 5):
    for col in range(row):
        print("*", end="")
    print()
~~~

### 7. Print an increasing number triangle
**Output:**
~~~~text
1
12
123
1234
~~~~

~~~python
for row in range(1, 5):
    for col in range(1, row + 1):
        print(col, end="")
    print()
~~~

## Common mistakes
- Off-by-one errors in range endpoints.
- Infinite while loops when the condition variable is never updated.
- Updating an accumulator in the wrong place.
- Forgetting special cases such as input zero.

## Complexity
The nested-loop patterns above take O(r × c) time for a rectangle, or O(n²) time for a triangle with n rows. Auxiliary space is O(1).
