# Problem 12 — Remove Duplicates from a Sorted Array

## Question
Remove duplicates from a sorted array so each distinct value appears once.

## Original submitted attempt — extra list
```python
a = [1, 1, 2, 2, 3, 4, 4, 5]
removedup=[]
for i in a:
    if(i not in removedup):
        removedup.append(i)
print(removedup)
```

## Explanation of first attempt
It appends a value only if it is not already in removedup. This is easy to understand, but membership checking in a list can take O(n), making the total worst-case time O(n²). It also uses O(n) extra space.

## Original submitted code — two pointers / in-place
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
- This approach assumes the input is sorted, so duplicates are adjacent.
- start tracks the last unique value's position.
- end scans from the second element.
- When a new value appears, move start forward and copy the new value there.
- Delete the unused tail after scanning.

## Complexity
Two-pointer approach: O(n) time and O(1) auxiliary space.

## Important
The original function also returns an empty list for empty input; a separate empty-list guard is not required for this exact implementation.
