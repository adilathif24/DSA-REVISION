# String Revision — Worked Set

## 1. Count vowels
```python
text = "education"
vowels = "aeiou"
count = 0
for char in text.lower():
    if char in vowels:
        count += 1
print(count)  # 5
```
O(n) time, O(1) space.

## 2. Remove spaces
```python
text = "data structures"
result = ""
for char in text:
    if char != " ":
        result += char
print(result)  # datastructures
```
For large strings, use a list and join to avoid repeated immutable-string concatenation.

## 3. Count words
```python
text = "learn python learn dsa"
words = text.split()
frequency = {}
for word in words:
    frequency[word] = frequency.get(word, 0) + 1
print(frequency)  # {'learn': 2, 'python': 1, 'dsa': 1}
```
O(n) average time, O(k) space for distinct words.
