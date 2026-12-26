# Problem 3: Multiply Digits

**Question:** Find the product of all digits in a non-negative integer.  
**Input:** 234 | **Output:** 24

~~~python
n = 234
product = 1
if n == 0:
    product = 0
else:
    while n > 0:
        digit = n % 10
        product *= digit
        n //= 10
print(product)
~~~

**Dry run:** 234 → product 4 → product 12 → product 24.

**Complexity:** O(d) time, O(1) space. Any number containing digit 0 has product 0.
