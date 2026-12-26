# insertion position

**Level:** Easy

## Question
Return first index where target can be inserted in sorted array. [1,3,5], 4 -> 2.

## Logic
Find lower bound: first value >= target.

## Python solution
```python
def lower(a,t):
    l,r=0,len(a)
    while l<r:
        m=(l+r)//2
        if a[m]<t: l=m+1
        else: r=m
    return l
print(lower([1,3,5],4))
```

## Complexity
Time: O(log n). Auxiliary space: O(1).

## Edge case
Target larger than all -> len(a).

## Interview cross-question
**Why is binary search applicable?** The search space is ordered or the feasibility predicate is monotonic; each step discards a portion that cannot contain the answer.
