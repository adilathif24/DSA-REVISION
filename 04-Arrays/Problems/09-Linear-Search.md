# Problem 9 — Linear Search

## Question
Find the index of target in an array. Return -1 when it is not present.

## Original submitted code
```python
def linearsearch(a,target):
    for i in range(len(a)):
        if(a[i]==target):
            return i
            break
    return -1
print(linearsearch([10, 25, 7, 40, 15],40))
```

## Output
```text
3
```

## Explanation
- Check each index from left to right.
- If the value equals target, return its index immediately.
- If the loop finishes without a match, return -1.
- break after return is unreachable and unnecessary because return exits the function.

## Complexity
Best case O(1), worst case O(n), auxiliary space O(1).
