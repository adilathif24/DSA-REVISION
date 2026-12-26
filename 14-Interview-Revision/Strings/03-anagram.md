# anagram

**Level:** Medium

## Question
Check whether two strings have identical character counts. listen, silent -> True.

## Logic
Count characters in one string and subtract the other.

## Python solution
```python
def solve(a,b):
    if len(a)!=len(b): return False
    counts={}
    for c in a: counts[c]=counts.get(c,0)+1
    for c in b:
        if counts.get(c,0)==0: return False
        counts[c]-=1
    return True
print(solve('listen','silent'))
```

## Complexity
Time: O(n) average. Auxiliary space: O(k).

## Edge case
Case sensitive; k distinct characters.

## Interview practice
Trace the example by hand. Explain why the algorithm works and compare it with a brute-force approach.
