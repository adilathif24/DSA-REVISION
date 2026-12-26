# two sum

**Level:** Easy

## Question
Find indices of two numbers adding to target. [2,7,11,15], 9 -> [0,1].

## Approach
Store earlier values and their indices; look for the complement before inserting.

## Python solution
```python
def solve(a, target):
    seen = {}
    for i, x in enumerate(a):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []

print(solve([2,7,11,15], 9))
```

## Complexity
- Time: O(n) average
- Auxiliary space: O(n)

## Edge case
[3,3], target 6 works because lookup precedes insertion.

## Interview follow-up
**How do you validate the solution?** Trace the sample manually, then test the edge case above and compare against a simple brute-force implementation.
