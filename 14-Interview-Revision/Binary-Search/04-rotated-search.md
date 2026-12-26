# rotated search

**Level:** Medium

## Question
Find target in rotated sorted array of distinct values. [4,5,6,7,0,1,2], 0 -> 4.

## Logic
At least one half is sorted; check whether target lies in that half.

## Python solution
```python
def solve(a,t):
    l,r=0,len(a)-1
    while l<=r:
        m=(l+r)//2
        if a[m]==t: return m
        if a[l]<=a[m]:
            if a[l]<=t<a[m]: r=m-1
            else: l=m+1
        else:
            if a[m]<t<=a[r]: l=m+1
            else: r=m-1
    return -1
print(solve([4,5,6,7,0,1,2],0))
```

## Complexity
Time: O(log n). Auxiliary space: O(1).

## Edge case
Distinct values required.

## Interview cross-question
**Why is binary search applicable?** The search space is ordered or the feasibility predicate is monotonic; each step discards a portion that cannot contain the answer.
