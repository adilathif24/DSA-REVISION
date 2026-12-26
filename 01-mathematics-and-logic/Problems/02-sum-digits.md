# Problem 2: Sum of Digits

**Question:** Find the sum of all digits in a non-negative integer.  
**Input:** 538 | **Output:** 16

~~~python
n = 538
total = 0
while n > 0:
    digit = n % 10
    total += digit
    n //= 10
print(total)
~~~

**Logic:** n % 10 extracts the last digit; n // 10 removes it.

**Dry run:** 538: total 8; 53: total 11; 5: total 16; stop at 0.

**Complexity:** O(d) time, O(1) space. Input 0 produces 0.
