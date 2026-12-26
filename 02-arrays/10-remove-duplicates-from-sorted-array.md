# Remove Duplicates from a Sorted Array

**Status:** Practised

## Problem
Keep each distinct value once. Example: `[1,1,2,2,3,4,4,5]` → `[1,2,3,4,5]`.

## My submitted code — first attempt
```python
a = [1, 1, 2, 2, 3, 4, 4, 5]
removedup=[]
for i in a:
    if(i not in removedup):
        removedup.append(i)
print(removedup)
```
Correct output, but membership in a growing list can make worst-case time O(n²); extra space O(n).

## My submitted code — two pointers
```python
def removing_dup_without_using_any_method_variables(a):
    start=0
    for end in range(1,len(a)):
        if(a[end]!=a[start]):
            start+=1
            a[start]=a[end]
    del a[start+1:]
    return a
print(removing_dup_without_using_any_method_variables([1,1,2,3,4]))
```

## Explanation
Sorted input puts duplicates next to each other. `start` tracks the last unique position; `end` scans. When a new value appears, advance start and write it. Delete the unused tail.

## Complexity
Two-pointer method: O(n) time, O(1) auxiliary space, in-place.

## Assumption and edge cases
Input must be sorted. Empty list also returns empty list. Test one value and all-equal values.

## Interview follow-ups
Why does sorted input help? How would the problem change for unsorted input?