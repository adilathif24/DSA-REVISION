# product except self

**Level:** Medium

## Question
Return products of all other elements without division. [1,2,3,4] -> [24,12,8,6].

## Approach
Store prefix products in output, then multiply by suffix products.

## Python solution
```python
def solve(a):
    out = [1] * len(a)
    prefix = 1
    for i in range(len(a)):
        out[i] = prefix
        prefix *= a[i]
    suffix = 1
    for i in range(len(a)-1, -1, -1):
        out[i] *= suffix
        suffix *= a[i]
    return out

print(solve([1,2,3,4]))
```

## Complexity
- Time: O(n)
- Auxiliary space: O(1) excluding output

## Edge case
[1,0,3] -> [0,3,0].

## Interview follow-up
**How do you validate the solution?** Trace the sample manually, then test the edge case above and compare against a simple brute-force implementation.
