# Count Even and Odd Digits

## Question
Count the even and odd digits in a number.

**Example:** 123456 → even = 3, odd = 3.

## Python code
```python
n = 123456
n = abs(n)
even = 0
odd = 0

if n == 0:
    even = 1
else:
    while n > 0:
        digit = n % 10
        if digit % 2 == 0:
            even += 1
        else:
            odd += 1
        n //= 10

print("Even:", even, "Odd:", odd)  # Even: 3 Odd: 3
```

## Explanation
Extract digits one by one. A digit divisible by 2 is even; otherwise it is odd. Zero is one even digit.

**Complexity:** O(d) time, O(1) space.

## Practice
2468 → even 4, odd 0; 135 → even 0, odd 3.
