# longest unique

**Level:** Medium

## Question
Length of longest substring without repeated characters. abcabcbb -> 3.

## Logic
Maintain a window and last seen indices.

## Python solution
```python
def solve(s):
    last={}; l=best=0
    for r,c in enumerate(s):
        if c in last: l=max(l,last[c]+1)
        last[c]=r
        best=max(best,r-l+1)
    return best
print(solve('abcabcbb'))
```

## Complexity
Time: O(n) average. Auxiliary space: O(k).

## Edge case
abba -> 2; never move left boundary backward.

## Interview practice
Trace the example by hand. Explain why the algorithm works and compare it with a brute-force approach.
