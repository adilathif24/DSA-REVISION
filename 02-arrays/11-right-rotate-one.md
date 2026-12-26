# Problem 11 — Right Rotate an Array by One

**Question:** Move the last element to the beginning and shift all other elements one position right.

**Example:** `[10, 20, 30, 40, 50]` → `[50, 10, 20, 30, 40]`.

## My submitted code

```python
a = [10, 20, 30, 40, 50]
if a:
    last = a[-1]
    for i in range(len(a) - 1, 0, -1):
        a[i] = a[i - 1]
    a[0] = last
print(a)
```

## Explanation

Save the last element. Traverse indices from right to left, copying each previous element into the current position. Finally, put the saved last element at index zero.

## Complexity

- Time: O(n).
- Auxiliary space: O(1).

## Edge cases

Empty list is handled by the `if a` guard. A one-element list remains unchanged.

## Interview follow-ups

1. Why must the loop move backwards?
2. What could go wrong if you traverse forwards?
3. How is right rotation different from left rotation?
