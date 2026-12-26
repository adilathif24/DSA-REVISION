# First Non-Repeating Character

## Question
Return the first character that occurs exactly once.

```python
text = "swiss"
frequency = {}
for char in text:
    frequency[char] = frequency.get(char, 0) + 1

answer = None
for char in text:
    if frequency[char] == 1:
        answer = char
        break
print(answer)  # w
```

Build frequencies first, then scan the original string to preserve order. O(n) time, O(k) space.

Practice: "leetcode" → "l"; "aabb" → None.
