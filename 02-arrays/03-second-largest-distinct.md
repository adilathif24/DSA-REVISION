# Problem 03 — Second-Largest Distinct Element

**Question:** Find the second-largest distinct value in a list. First understand the sorting-based attempt, then compare it with a one-pass approach.

**Example:** `[10, 25, 7, 40, 15]` → `25`

## My submitted code

```python
a = [10, 25, 7, 40, 15]
sortedlist=sorted(set(a))
print(sortedlist)
print(sortedlist[-2])
```

## Explanation of my approach

- `set(a)` removes duplicate values.
- `sorted(...)` sorts the distinct values in ascending order.
- `[-2]` selects the second value from the end.

## Complexity of submitted approach

- Time: O(n log n) due to sorting.
- Space: O(n) for the set and sorted result.

## Important constraint

This is correct when there are at least two distinct values, but it does not satisfy a question that forbids sorting or sets. A one-pass two-variable approach is a useful next optimization to learn.

## Edge cases

- All values equal: no second-largest distinct value.
- Fewer than two distinct values: handle explicitly.
- Negative values: sorting handles them correctly.

## Interview follow-ups

1. What does distinct mean?
2. Why can sorting be slower than one traversal?
3. How would you solve this in O(n) time and O(1) extra space?
