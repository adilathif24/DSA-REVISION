# Problem 09 — Remove Duplicates from a Sorted Array

**Question:** Given a sorted list, remove duplicate values in place so each distinct value appears once.

**Example:** `[1, 1, 2, 2, 3, 4, 4, 5]` → `[1, 2, 3, 4, 5]`.

## My first submitted approach

```python
a = [1, 1, 2, 2, 3, 4, 4, 5]
removedup=[]
for i in a:
    if(i not in removedup):
        removedup.append(i)
print(removedup)
```

This builds a new list. The membership test scans the result list, so worst-case time can be O(n²); extra space is O(n).

## My submitted code — two pointers, in place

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

Because the list is sorted, duplicates are adjacent. `start` tracks the last unique position. `end` scans from the second element. When a new value appears, move `start` forward and copy the new value there. Finally, delete the unused tail.

## Complexity

- Time: O(n).
- Auxiliary space: O(1).

## Edge cases

Empty list, one value, all values equal, and all values distinct. The submitted function also returns an empty list for empty input.

## Interview follow-ups

1. Why does sorting make this easier?
2. Why does the method fail to remove all duplicates from an unsorted list?
3. What is the difference between in-place modification and building a new list?
