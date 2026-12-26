# trapping rain water

**Level:** Hard

## Question
Given nonnegative bar heights, return trapped water. [4,2,0,3,2,5] -> 9.

## Approach
Process the lower side; its maximum determines the water at that position.

## Python solution
```python
def solve(h):
    l, r = 0, len(h)-1
    left_max = right_max = water = 0
    while l <= r:
        if h[l] <= h[r]:
            left_max = max(left_max, h[l])
            water += left_max - h[l]
            l += 1
        else:
            right_max = max(right_max, h[r])
            water += right_max - h[r]
            r -= 1
    return water

print(solve([4,2,0,3,2,5]))
```

## Complexity
- Time: O(n)
- Auxiliary space: O(1)

## Edge case
[] -> 0; increasing heights -> 0.

## Interview follow-up
**How do you validate the solution?** Trace the sample manually, then test the edge case above and compare against a simple brute-force implementation.
