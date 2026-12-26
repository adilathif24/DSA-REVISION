# Reverse an Array

**Status:** Practised

## Problem
Reverse the order. Example: `[10,20,30,40,50]` → `[50,40,30,20,10]`.

## My submitted code — build a new list
```python
a = [10, 20, 30, 40, 50]
rev=[]
for i in range(len(a)-1,-1,-1):
    rev.append(a[i])
print(rev)
```
Time O(n); extra space O(n).

## My submitted code — two pointers, in place
```python
def reversearray(a):
    left=0
    right=len(a)-1
    while(left<right):
        a[left],a[right]=a[right],a[left]
        left+=1
        right-=1
    return a
print(reversearray([12,90,89]))
```

## Explanation
Pointers start at opposite ends. Swap values, move left forward and right backward, and stop when they meet/cross.

## Complexity
Both take O(n) time. First uses O(n) extra space; in-place two-pointer method uses O(1) auxiliary space.

## Edge cases
Empty list, one item, even/odd length, duplicates.

## Interview answer
“I use two pointers at opposite ends, swap, and move inward until they meet. This is O(n) time and O(1) extra space.”