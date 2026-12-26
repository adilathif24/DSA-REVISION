# maximum subarray

**Level:** Medium

## Question
Find the largest sum of a nonempty contiguous subarray. [-2,1,-3,4,-1,2,1,-5,4] -> 6.

## Approach
Kadane: either extend the previous segment or start at the current element.

## Python solution
```python
def solve(a):
    if not a:
        return None
    ending = best = a[0]
    for x in a[1:]:
        ending = max(x, ending + x)
        best = max(best, ending)
    return best

print(solve([-2,1,-3,4,-1,2,1,-5,4]))
```

## Complexity
- Time: O(n)
- Auxiliary space: O(n) due to slice

## Edge case
All negative: [-4,-2] -> -2. Iterate by index to avoid the slice.

## Interview follow-up
**How do you validate the solution?** Trace the sample manually, then test the edge case above and compare against a simple brute-force implementation.
