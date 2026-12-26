# Problem 11 — Move Zeroes to the End

## Question
Move all zeroes to the end while keeping the relative order of non-zero elements unchanged.

## Original submitted code
```python
def moving_zeroes_at_end_with_following_same_sequence(a):
    start=0
    for end in range(len(a)):
        if(a[end]!=0):
            a[start],a[end]=a[end],a[start]
            start+=1
    return a
print(moving_zeroes_at_end_with_following_same_sequence([0, 1, 0, 3, 12]))
```

## Output
```text
[1, 3, 12, 0, 0]
```

## Explanation
- end scans every element.
- start marks the next position where a non-zero value should be placed.
- When a non-zero is found, swap it into the start position and advance start.
- The relative order of non-zero values is preserved.

## Complexity
Time O(n), auxiliary space O(1).

## Pattern
Two pointers: one scanning pointer and one placement pointer.
