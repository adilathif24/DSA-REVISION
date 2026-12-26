# minimum rotated

**Level:** Medium

## Question
Find minimum in rotated sorted array of distinct values. [3,4,5,1,2] -> 1.

## Logic
Compare middle with right to locate the pivot.

## Python solution
```python
def solve(a):
    if not a: return None
    l,r=0,len(a)-1
    while l<r:
        m=(l+r)//2
        if a[m]>a[r]: l=m+1
        else: r=m
    return a[l]
print(solve([3,4,5,1,2]))
```

## Complexity
Time: O(log n). Auxiliary space: O(1).

## Edge case
Unrotated array returns first value.

## Interview cross-question
**Why is binary search applicable?** The search space is ordered or the feasibility predicate is monotonic; each step discards a portion that cannot contain the answer.
