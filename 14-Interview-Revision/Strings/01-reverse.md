# reverse

**Level:** Easy

## Question
Reverse a string without slicing. hello -> olleh.

## Logic
Build characters in reverse index order.

## Python solution
```python
def solve(s):
    out=[]
    for i in range(len(s)-1,-1,-1): out.append(s[i])
    return ''.join(out)
print(solve('hello'))
```

## Complexity
Time: O(n). Auxiliary space: O(n).

## Edge case
Empty string returns empty string.

## Interview practice
Trace the example by hand. Explain why the algorithm works and compare it with a brute-force approach.
