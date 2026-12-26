# Problem 1: Even or Odd

**Question:** Given an integer n, determine whether it is even or odd.  
**Input:** 14 | **Output:** Even

~~~python
n = 14
if n % 2 == 0:
    print("Even")
else:
    print("Odd")
~~~

**Logic and dry run:** 14 % 2 = 0, so print Even. Modulo gives the remainder after division.

**Complexity:** O(1) time, O(1) space.  
**Edge cases:** 0 is even; negative even numbers are also even.
