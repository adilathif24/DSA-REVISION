# Reverse a String

## Question
Reverse "python" to "nohtyp".

## Loop approach
```python
text = "python"
reversed_text = ""
for char in text:
    reversed_text = char + reversed_text
print(reversed_text)  # nohtyp
```

## Two-pointer approach
```python
chars = list("python")
left = 0
right = len(chars) - 1
while left < right:
    chars[left], chars[right] = chars[right], chars[left]
    left += 1
    right -= 1
print("".join(chars))  # nohtyp
```

The two-pointer method reverses the character list in place. O(n) time, O(n) space for the list. Repeated string concatenation can take O(n²).

## Practice
Reverse "hello", "a" and "".
