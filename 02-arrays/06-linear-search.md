# Problem 06 — Linear Search

**Question:** Find the index of a target value. Return -1 if it is not present.

**Example:** List `[10, 25, 7, 40, 15]`, target `40` → index `3`.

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

Check each element from left to right. If it equals the target, return its index immediately. If the loop finishes without a match, return -1.

## Code review note

The code is correct. The `break` after `return` is unreachable because `return` exits the function immediately; it can be removed in a later cleaned-up version without changing the logic.

## Complexity

- Best-case time: O(1), target is first.
- Worst-case time: O(n), target is last or absent.
- Auxiliary space: O(1).

## Edge cases

Empty list, target absent, duplicate target values (returns first index).

## Interview follow-ups

1. Why does linear search work on an unsorted list?
2. What does -1 indicate?
3. When is binary search applicable?
