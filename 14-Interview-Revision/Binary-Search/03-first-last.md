# first last

**Level:** Medium

## Question
Find first and last index of target in sorted array. [1,2,2,2,4], 2 -> [1,3].

## Logic
Find lower and upper bounds using two binary searches.

## Python solution
```python
def bound(a,t,upper=False):
    l,r=0,len(a)
    while l<r:
        m=(l+r)//2
        if a[m]<t or (upper and a[m]==t): l=m+1
        else: r=m
    return l

def solve(a,t):
    l=bound(a,t)
    if l==len(a) or a[l]!=t: return [-1,-1]
    return [l,bound(a,t,True)-1]
print(solve([1,2,2,2,4],2))
```

## Complexity
Time: O(log n). Auxiliary space: O(1).

## Edge case
Absent target -> [-1,-1].

## Interview cross-question
**Why is binary search applicable?** The search space is ordered or the feasibility predicate is monotonic; each step discards a portion that cannot contain the answer.
