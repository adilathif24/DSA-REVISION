# palindrome

**Level:** Easy

## Question
Check whether a string reads the same both ways. level -> True.

## Logic
Compare characters from both ends.

## Python solution
```python
def solve(s):
    l,r=0,len(s)-1
    while l<r:
        if s[l]!=s[r]: return False
        l+=1; r-=1
    return True
print(solve('level'))
```

## Complexity
Time: O(n). Auxiliary space: O(1).

## Edge case
Case sensitive; empty string is a palindrome.

## Interview practice
Trace the example by hand. Explain why the algorithm works and compare it with a brute-force approach.
