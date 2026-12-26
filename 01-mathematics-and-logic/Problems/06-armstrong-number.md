# Problem 6: Armstrong Number

**Question:** An n-digit number is Armstrong when the sum of each digit raised to power n equals the original number.  
**Input:** 153 | **Output:** Armstrong number (1³ + 5³ + 3³ = 153)

~~~python
n = 153
original = n
digits = 0
temp = n
if temp == 0:
    digits = 1
else:
    while temp > 0:
        digits += 1
        temp //= 10

total = 0
temp = n
while temp > 0:
    digit = temp % 10
    total += digit ** digits
    temp //= 10

if total == original:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
~~~

**Dry run:** 153 has 3 digits. 1³ + 5³ + 3³ = 1 + 125 + 27 = 153.

**Complexity:** O(d) time, O(1) space.
