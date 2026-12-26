# Problem 10 — Left Rotate an Array by One

**Question:** Move the first element to the end and shift all remaining elements one position left.

**Example:** `[10, 20, 30, 40, 50]` → `[20, 30, 40, 50, 10]`.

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

Save the first value because it will be overwritten. Shift each next element one position left, then place the saved value at the final index.

## Code review note

The submitted code produces the correct output. The assignment `a[-1]=shifting` is inside the loop, so it repeats unnecessarily. It can be placed once after the loop; this is a cleanup, not a change to the core approach.

## Complexity

- Time: O(n).
- Auxiliary space: O(1).

## Edge cases

Empty list needs a guard before accessing `a[0]`; one-element list remains unchanged.

## Interview follow-ups

1. Why must the first element be saved?
2. What is the difference between shifting and swapping?
3. How would you rotate by K positions?
