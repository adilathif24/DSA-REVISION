# Second Largest Distinct Element

**Status:** Practised; optimal-pattern revision pending

## Problem
Find the second-largest distinct value. Example: `[10,25,7,40,15]` → `25`.

## My submitted code
```python
a = [10, 25, 7, 40, 15]
sortedlist=sorted(set(a))
print(sortedlist)
print(sortedlist[-2])
```

## Explanation
`set(a)` removes duplicates; `sorted(...)` sorts the unique values; `[-2]` selects the second-largest.

## Review / constraints
Correct when at least two distinct values exist. If the question prohibits sorting or sets, this approach violates that restriction. It also needs handling when fewer than two distinct values exist.

## Complexity
Expected set construction O(n), sorting O(n log n), extra storage O(n).

## Edge cases
All equal, one distinct value, negative values, duplicate maximum.

## Interview follow-up
Can you solve it in one traversal with two tracking variables?