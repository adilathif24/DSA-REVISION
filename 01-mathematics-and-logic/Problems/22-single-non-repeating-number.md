# Single Non-Repeating Number

## Question
Every value appears twice except one. Find the single value using XOR.

```python
a = [4, 1, 2, 1, 2]
answer = 0
for value in a:
    answer ^= value
print(answer)  # 4
```

## Explanation
Duplicate pairs cancel because x ^ x = 0. XOR with zero leaves the value unchanged. The unique value remains.

**Complexity:** O(n) time, O(1) extra space.

**Assumption:** Every other value occurs exactly twice and one value occurs once.
