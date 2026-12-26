# Character Frequency — Dictionary and Counter

## Dictionary approach
```python
text = "banana"
frequency = {}
for char in text:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1
print(frequency)  # {'b': 1, 'a': 3, 'n': 2}
```

## Counter approach
```python
from collections import Counter
print(Counter("banana"))  # Counter({'a': 3, 'n': 2, 'b': 1})
```

A dictionary shows the underlying logic; Counter is a convenient standard-library tool. O(n) time, O(k) space.

Practice: Count each character in "mississippi".
