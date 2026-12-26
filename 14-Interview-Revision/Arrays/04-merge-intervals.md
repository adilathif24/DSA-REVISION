# merge intervals

**Level:** Medium

## Question
Merge overlapping closed intervals. [[1,3],[2,6],[8,10]] -> [[1,6],[8,10]].

## Approach
Sort by start; extend the last interval when overlapping.

## Python solution
```python
def solve(intervals):
    out = []
    for start, end in sorted(intervals):
        if out and start <= out[-1][1]:
            out[-1][1] = max(out[-1][1], end)
        else:
            out.append([start, end])
    return out

print(solve([[1,3],[2,6],[8,10]]))
```

## Complexity
- Time: O(n log n)
- Auxiliary space: O(n)

## Edge case
Empty input -> []; touching closed intervals merge.

## Interview follow-up
**How do you validate the solution?** Trace the sample manually, then test the edge case above and compare against a simple brute-force implementation.
