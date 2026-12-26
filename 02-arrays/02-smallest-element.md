# Problem 02 — Find the Smallest Element

**Question:** Given a list of integers, find the smallest element. Practise the loop-based approach without using `min()`.

**Example:** `[10, 25, 7, 40, 15]` → `7`

## My submitted attempt

The recorded attempt used Python's built-in `min(a)` and produced the correct result. The exact full snippet is not available in the current code record.

## Reference implementation — loop approach

```python
a = [10, 25, 7, 40, 15]
smallest = a[0]
for i in range(len(a)):
    if a[i] < smallest:
        smallest = a[i]
print(smallest)
```

## Explanation

Initialize the answer with the first element. Compare each element and update the answer whenever a smaller value is found.

## Complexity

- Time: O(n).
- Auxiliary space: O(1).

## Edge cases

- All negative numbers.
- Duplicate minimum values.
- A single-element list.
- Empty list requires a guard before reading `a[0]`.

## Interview follow-ups

1. Why is initializing with zero unsafe?
2. Can the smallest and largest values be found in one traversal?
3. What changes if the list is empty?
