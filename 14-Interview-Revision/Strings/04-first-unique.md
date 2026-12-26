# first unique

**Level:** Medium

## Question
Return index of first non-repeating character. leetcode -> 0.

## Logic
Count first, then scan in original order.

## Python solution
```python
def solve(s):
    freq={}
    for c in s: freq[c]=freq.get(c,0)+1
    for i,c in enumerate(s):
        if freq[c]==1: return i
    return -1
print(solve('leetcode'))
```

## Complexity
Time: O(n) average. Auxiliary space: O(k).

## Edge case
All repeated -> -1.

## Interview practice
Trace the example by hand. Explain why the algorithm works and compare it with a brute-force approach.
