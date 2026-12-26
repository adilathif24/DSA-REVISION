# Move Zeroes to the End

**Status:** Practised

## Problem
Move all zeroes to the end while preserving non-zero relative order. Example: `[0,1,0,3,12]` → `[1,3,12,0,0]`.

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

## Explanation
`end` scans the list. `start` marks the next position for a non-zero value. Swap a non-zero into that position and increment start.

## Complexity
Time O(n); auxiliary space O(1). This is a stable rearrangement: non-zero values retain their order.

## Review
The submitted executable code uses `range(len(a))`, so every accessed index is valid. Accessing `a[len(a)]` would be out of range, but that is not in this code.

## Edge cases
No zeroes, all zeroes, empty list, one element.

## Interview follow-up
Why is preserving relative order called stability?