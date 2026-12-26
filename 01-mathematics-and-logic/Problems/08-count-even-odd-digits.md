# Problem 8: Count Even and Odd Digits

**Question:** Count even and odd digits in a non-negative integer.  
**Input:** 52831 | **Output:** Even digits: 2, Odd digits: 3

~~~python
n = 52831
even_count = 0
odd_count = 0
if n == 0:
    even_count = 1
else:
    while n > 0:
        digit = n % 10
        if digit % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
        n //= 10
print("Even digits:", even_count)
print("Odd digits:", odd_count)
~~~

**Dry run:** 5 odd, 2 even, 8 even, 3 odd, 1 odd → even 2, odd 3.

**Complexity:** O(d) time, O(1) space. Zero has one even digit.
