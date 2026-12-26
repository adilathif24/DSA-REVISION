# find target

**Level:** Easy

## Question
Find target index in sorted array; [1,3,5,7], 5 -> 2.

## Logic
Discard the half that cannot contain the target.

## Python solution
```python
def search(a, t):
    l, r = 0, len(a)-1
    while l <= r:
        m = (l+r)//2
        if a[m] == t: return m
        if a[m] < t: l = m+1
        else: r = m-1
    return -1
print(search([1,3,5,7], 5))
```

## Complexity
Time: O(log n). Auxiliary space: O(1).

## Edge case
Empty array returns -1.

## Interview cross-question
**Why is binary search applicable?** The search space is ordered or the feasibility predicate is monotonic; each step discards a portion that cannot contain the answer.
