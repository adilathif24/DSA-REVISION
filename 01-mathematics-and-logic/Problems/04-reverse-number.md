# Problem 4: Reverse a Number

**Question:** Reverse the digits of a non-negative integer.  
**Input:** 5302 | **Output:** 2035

~~~python
n = 5302
reversed_number = 0
while n > 0:
    digit = n % 10
    reversed_number = reversed_number * 10 + digit
    n //= 10
print(reversed_number)
~~~

**Logic:** Move the last digit from n onto the end of the reversed number.

**Dry run:** take 2 → 2; take 0 → 20; take 3 → 203; take 5 → 2035.

**Complexity:** O(d) time, O(1) space. Leading zeroes disappear: reversing 1200 gives 21.
