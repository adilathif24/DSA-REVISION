# kmp

**Level:** Hard

## Question
Find all starting indices of pattern in text, including overlaps. ababa, aba -> [0,2]. Pattern is nonempty.

## Logic
Build longest proper prefix-suffix table; on mismatch reuse the matched prefix.

## Python solution
```python
def solve(s,p):
    if not p: return []
    lps=[0]*len(p); j=0
    for i in range(1,len(p)):
        while j and p[i]!=p[j]: j=lps[j-1]
        if p[i]==p[j]: j+=1
        lps[i]=j
    out=[]; j=0
    for i,c in enumerate(s):
        while j and c!=p[j]: j=lps[j-1]
        if c==p[j]: j+=1
        if j==len(p):
            out.append(i-j+1); j=lps[j-1]
    return out
print(solve('ababa','aba'))
```

## Complexity
Time: O(n+m). Auxiliary space: O(m) excluding output.

## Edge case
Overlapping matches are included.

## Interview practice
Trace the example by hand. Explain why the algorithm works and compare it with a brute-force approach.
