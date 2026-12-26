# Linear Search

**Status:** Practised

## Problem
Return the first index of target, or -1 if absent. Example: list `[10,25,7,40,15]`, target 40 → 3.

## My submitted code
```python
def linearsearch(a,target):
    for i in range(len(a)):
        if(a[i]==target):
            return i
            break
    return -1
print(linearsearch([10, 25, 7, 40, 15],40))
```

## Explanation
Check each index. Return immediately when a match is found; if the loop finishes, return -1.

## Review
Correct. `break` after `return` is unreachable because return exits the function.

## Complexity
Best O(1); worst O(n); auxiliary space O(1).

## Edge cases
Empty list, target absent, first/last position, duplicates.

## Interview answer
“Linear search checks elements sequentially and works even when data is unsorted. Worst-case time is O(n), with O(1) extra space.”