# Problem 01 — Find the Largest Element

**Question:** Given a list of integers, find and print the largest element without using `max()`.

**Example:** `[10, 25, 7, 40, 15]` → `40`

## Logic

Assume the first element is the largest. Visit every element. If the current element is larger than the stored largest value, update it.

## My submitted code

```python
a = [10, 25, 7, 40, 15]
largest=a[0]
for i in range(len(a)):
    if(a[i]>largest):
        largest=a[i]
print(largest)
```

## Explanation and dry run

- Start with `largest = 10`.
- Compare 10, 25, 7, 40, and 15 with the current largest.
- Update to 25, then to 40.
- 15 is not larger than 40, so the answer remains 40.

## Complexity

- Time: O(n), one traversal.
- Auxiliary space: O(1), one tracking variable.

## Edge cases

- One element: that element is the answer.
- All negative values: initialization from the first element still works.
- Empty list: this implementation needs an empty-input check before accessing `a[0]`.

## Interview follow-ups

1. Why initialize with the first element instead of zero?
2. What is the complexity?
3. How would you find the second-largest distinct value?
