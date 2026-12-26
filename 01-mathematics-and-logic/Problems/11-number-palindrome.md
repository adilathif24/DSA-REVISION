# Check Numeric Palindrome

## Question
Check whether a number reads the same forward and backward.

**Example:** 1221 → palindrome; 123 → not palindrome.

## Python code
```python
n = 1221
original = n
temp = n
reverse = 0

if n < 0:
    is_palindrome = False
else:
    while temp > 0:
        digit = temp % 10
        reverse = reverse * 10 + digit
        temp //= 10
    is_palindrome = (original == reverse)

print(is_palindrome)  # True
```

## Explanation
Reverse the number without changing the original. Compare the reversed value with the original. Negative numbers are treated as non-palindromes here.

**Complexity:** O(d) time, O(1) space.

## Practice
121 → True; 10 → False; -121 → False.
