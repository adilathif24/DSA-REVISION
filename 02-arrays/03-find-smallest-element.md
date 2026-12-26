# Find the Smallest Element

**Status:** Practised

## Problem
Find the smallest value. Example: `[10,25,7,40,15]` → `7`.

## My submitted code
```python
a = [10, 25, 7, 40, 15]
print(min(a))
```

## Review / improvement notes
Correct output. If the exercise prohibits built-in helpers, `min()` does not meet the constraint. A separate manual-scan reference approach is:

```python
smallest = a[0]
for i in range(len(a)):
    if a[i] < smallest:
        smallest = a[i]
print(smallest)
```

This is a reference approach, not a replacement for my attempt.

## Complexity
Both approaches take O(n) time and O(1) auxiliary space for a normal list scan.

## Edge cases
One element, all-negative values, repeated minimum, empty list.

## Interview follow-up
Why initialise from the first element rather than zero? Because every value may be positive or negative.