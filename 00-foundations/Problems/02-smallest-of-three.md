# Problem 2: Smallest of Three Numbers

**Question:** Given three numbers, print the smallest.  
**Input:** 12, 5, 9 | **Output:** 5

~~~python
a, b, c = 12, 5, 9
if a <= b and a <= c:
    print(a)
elif b <= a and b <= c:
    print(b)
else:
    print(c)
~~~

**Dry run:** 12 is not the smallest. 5 is less than or equal to both 12 and 9, so print 5.

**Complexity:** O(1) time, O(1) space.  
**Edge cases:** All equal; two equal; smallest in any position.
