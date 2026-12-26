# Problem 08 — Move Zeroes to the End

**Question:** Move all zeroes to the end while keeping the relative order of non-zero elements unchanged.

**Example:** `[0, 1, 0, 3, 12]` → `[1, 3, 12, 0, 0]`.

## My submitted code

```python
def moving_zeroes_at_end_with_following_same_sequence(a):
    start=0
    for end in range(len(a)):
        if(a[end]!=0):
            a[start],a[end]=a[end],a[start]
            start+=1
    return a
print(moving_zeroes_at_end_with_following_same_sequence([0, 1, 0, 3, 12]))
```

## Explanation — two pointers

- `end` scans every element.
- `start` marks the next position where a non-zero value should go.
- When a non-zero value is found, swap it into position `start`, then increment `start`.
- The scan preserves the order of non-zero values.

## Complexity

- Time: O(n), one traversal.
- Auxiliary space: O(1), in-place swaps.

## Edge cases

No zeroes, all zeroes, zero at beginning/end, empty list, and one element.

## Interview follow-ups

1. What does stable order mean?
2. Why are two pointers useful here?
3. Can you solve it without swapping?
