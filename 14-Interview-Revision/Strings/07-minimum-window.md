# minimum window

**Level:** Hard

## Question
Find shortest substring of s containing all characters of t with multiplicity. ADOBECODEBANC, ABC -> BANC.

## Logic
Expand a window until all required counts are met, then shrink it.

## Python solution
```python
from collections import Counter
def solve(s,t):
    if not t: return ''
    need=Counter(t); have={}; missing=len(t)
    l=0; best=(float('inf'),0,0)
    for r,c in enumerate(s):
        have[c]=have.get(c,0)+1
        if have[c]<=need[c]: missing-=1
        while missing==0:
            if r-l+1<best[0]: best=(r-l+1,l,r+1)
            d=s[l]; have[d]-=1
            if have[d]<need[d]: missing+=1
            l+=1
    return s[best[1]:best[2]]
print(solve('ADOBECODEBANC','ABC'))
```

## Complexity
Time: O(n+m) average. Auxiliary space: O(k).

## Edge case
No covering window -> empty string; repeated target characters count separately.

## Interview practice
Trace the example by hand. Explain why the algorithm works and compare it with a brute-force approach.
