# koko bananas

**Level:** Hard

## Question
Find minimum integer eating speed to finish piles within h hours. [3,6,7,11], 8 -> 4.

## Logic
Feasibility is monotone: binary search speed and sum ceiling divisions.

## Python solution
```python
def solve(piles,h):
    if not piles: return 0
    if h<len(piles): return -1
    l,r=1,max(piles)
    while l<r:
        m=(l+r)//2
        hours=sum((p+m-1)//m for p in piles)
        if hours<=h: r=m
        else: l=m+1
    return l
print(solve([3,6,7,11],8))
```

## Complexity
Time: O(n log M). Auxiliary space: O(1).

## Edge case
Assume positive piles; impossible hours -> -1.

## Interview cross-question
**Why is binary search applicable?** The search space is ordered or the feasibility predicate is monotonic; each step discards a portion that cannot contain the answer.
