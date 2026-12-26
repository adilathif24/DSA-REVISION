# Problem 5: Numeric Palindrome

**Question:** Check whether an integer reads the same forward and backward.  
**Input:** 1221 | **Output:** Palindrome

~~~python
n = 1221
original = n
reversed_number = 0
while n > 0:
    digit = n % 10
    reversed_number = reversed_number * 10 + digit
    n //= 10

if original == reversed_number:
    print("Palindrome")
else:
    print("Not palindrome")
~~~

**Dry run:** 1221 reverses to 1221. The original and reversed values match.

**Complexity:** O(d) time, O(1) space. Single-digit non-negative integers are palindromes.
