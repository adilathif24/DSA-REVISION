# median sorted

**Level:** Hard

## Question
Find median of two sorted arrays without merging. [1,2], [3,4] -> 2.5.

## Logic
Partition the shorter array and compare boundary values.

## Python solution
```python
def median(a,b):
    if len(a)>len(b): return median(b,a)
    m,n=len(a),len(b)
    if not m+n: raise ValueError('empty')
    l,r=0,m
    while l<=r:
        i=(l+r)//2; j=(m+n+1)//2-i
        al=a[i-1] if i else float('-inf')
        ar=a[i] if i<m else float('inf')
        bl=b[j-1] if j else float('-inf')
        br=b[j] if j<n else float('inf')
        if al<=br and bl<=ar:
            return max(al,bl) if (m+n)%2 else (max(al,bl)+min(ar,br))/2
        if al>br: r=i-1
        else: l=i+1
print(median([1,2],[3,4]))
```

## Complexity
Time: O(log(min(m,n)+1)). Auxiliary space: O(1).

## Edge case
One array can be empty.

## Interview cross-question
**Why is binary search applicable?** The search space is ordered or the feasibility predicate is monotonic; each step discards a portion that cannot contain the answer.
