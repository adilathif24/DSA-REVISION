# Problem 7: Largest Digit

**Question:** Find the largest digit in a non-negative integer.  
**Input:** 5832 | **Output:** 8

~~~python
n = 5832
largest = 0
while n > 0:
    digit = n % 10
    if digit > largest:
        largest = digit
    n //= 10
print(largest)
~~~

**Dry run:** Digits encountered are 2, 3, 8, 5. The largest is 8.

**Complexity:** O(d) time, O(1) space. Input 0 gives 0.
