# Left Rotate an Array by One

**Status:** Practised

## Problem
Move first item to end. Example: `[10,20,30,40,50]` → `[20,30,40,50,10]`.

## My submitted code
```python
a = [10, 20, 30, 40, 50]
shifting=a[0]
for i in range(1,len(a)):
    a[i-1]=a[i]
    a[-1]=shifting
print(a)
```

## Explanation
Save first value, shift each later value one place left, then put the saved value at the end.

## Review / improvement notes
Correct output. `a[-1]=shifting` is inside the loop and repeats; it only needs to happen once after the loop. Original code remains above.

## Complexity
Time O(n); auxiliary space O(1).

## Edge cases
Empty list needs a guard before reading `a[0]`; one item stays unchanged.

## Interview follow-up
How can you rotate by K without repeating the operation K times?