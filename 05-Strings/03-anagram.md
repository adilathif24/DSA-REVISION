# Anagram Check

## Question
Two strings are anagrams when every character occurs the same number of times in both strings.

```python
from collections import Counter
first = "listen"
second = "silent"
print(Counter(first) == Counter(second))  # True
```

A set is not enough because it ignores repeated character counts. Counter compares frequencies.

**Complexity:** O(n+m) time and O(k) space for distinct characters.

Practice: "triangle"/"integral" → True; "aab"/"abb" → False.
