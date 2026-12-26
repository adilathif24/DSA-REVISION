# second largest

**Level:** Easy

## Question
Find the second largest distinct value without sorting. [4,1,4,3] -> 3.

## Approach
Track the largest and second largest distinct values.

## Python solution
```python
def solve(a):
    first = second = None
    for x in a:
        if first is None or x > first:
            second, first = first, x
        elif x != first and (second is None or x > second):
            second = x
    return second

print(solve([4,1,4,3]))
```

## Complexity
- Time: O(n)
- Auxiliary space: O(1)

## Edge case
[4,4] returns None; negative values work.

## Interview follow-up
**How do you validate the solution?** Trace the sample manually, then test the edge case above and compare against a simple brute-force implementation.
