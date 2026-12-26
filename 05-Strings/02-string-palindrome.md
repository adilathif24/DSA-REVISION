# String Palindrome

## Question
Check whether a string reads the same forward and backward.

```python
text = "madam"
left = 0
right = len(text) - 1
is_palindrome = True
while left < right:
    if text[left] != text[right]:
        is_palindrome = False
        break
    left += 1
    right -= 1
print(is_palindrome)  # True
```

Compare opposite ends and move inward. Any mismatch means false. O(n) time, O(1) extra space.

Practice: "level" → True; "hello" → False; "" → True.
