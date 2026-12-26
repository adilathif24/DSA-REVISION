# median two sorted

**Level:** Hard

## Question
Find median of two sorted arrays. [1,3], [2] -> 2. At least one is nonempty.

## Approach
Binary-search a partition of the shorter array so the left half has ceil(total/2) values.

## Python solution
```python
def solve(a, b):
    if len(a) > len(b):
        return solve(b, a)
    m, n = len(a), len(b)
    if m + n == 0:
        raise ValueError('Both arrays empty')
    lo, hi = 0, m
    while lo <= hi:
        i = (lo + hi) // 2
        j = (m + n + 1) // 2 - i
        al = a[i-1] if i else float('-inf')
        ar = a[i] if i < m else float('inf')
        bl = b[j-1] if j else float('-inf')
        br = b[j] if j < n else float('inf')
        if al <= br and bl <= ar:
            return max(al, bl) if (m+n)%2 else (max(al, bl)+min(ar, br))/2
        if al > br:
            hi = i-1
        else:
            lo = i+1

print(solve([1,3], [2]))
```

## Complexity
- Time: O(log(min(m,n)+1))
- Auxiliary space: O(1)

## Edge case
One empty array works; both empty raises ValueError.

## Interview follow-up
**How do you validate the solution?** Trace the sample manually, then test the edge case above and compare against a simple brute-force implementation.
