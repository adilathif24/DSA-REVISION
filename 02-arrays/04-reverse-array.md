# Problem 04 — Reverse an Array

**Question:** Reverse the order of the elements.

**Example:** `[10, 20, 30, 40, 50]` → `[50, 40, 30, 20, 10]`

## My submitted code — extra list

```python
a = [10, 20, 30, 40, 50]
rev=[]
for i in range(len(a)-1,-1,-1):
    rev.append(a[i])
print(rev)
```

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

**Extra-list approach:** start from the last index and append each element into a new list.

**Two-pointer approach:** place one pointer at each end. Swap the values, move left forward and right backward, and stop when the pointers meet or cross.

## Complexity

| Approach | Time | Auxiliary space |
|---|---:|---:|
| Build a reversed list | O(n) | O(n) |
| Swap with two pointers | O(n) | O(1) |

## Edge cases

Empty list, one element, even length, and odd length.

## Interview follow-ups

1. What does in-place mean?
2. Why does the two-pointer method use O(1) extra space?
3. Why is the loop condition `left < right`?
