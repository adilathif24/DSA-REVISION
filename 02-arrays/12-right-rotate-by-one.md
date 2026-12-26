# Right Rotate an Array by One

**Status:** Practised

## Problem
Move last item to front. Example: `[10,20,30,40,50]` → `[50,10,20,30,40]`.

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
Check non-empty list, save last value, shift right while traversing backwards, then put saved value at index zero.

## Complexity
Time O(n); auxiliary space O(1).

## Edge cases
Empty list, one element, two elements, duplicates.

## Interview answer
“I save the last element, shift the others right from the end to index one, and place the saved value at index zero. O(n) time and O(1) extra space.”