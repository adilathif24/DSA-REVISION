# Problem 1: Count Digits

**Question:** Count the digits in a non-negative integer.  
**Input:** 538 | **Output:** 3

~~~python
n = 538
if n == 0:
    count = 1
else:
    count = 0
    while n > 0:
        count += 1
        n //= 10
print(count)
~~~

**Logic:** Repeatedly remove the last digit using integer division by 10. Count each removal. Zero is a special case containing one digit.

**Dry run:** 538 → 53 (count 1) → 5 (count 2) → 0 (count 3).

**Complexity:** O(d) time, O(1) space, where d is the number of digits.
