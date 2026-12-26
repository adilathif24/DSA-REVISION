# Problem 7 — Reverse an Array

## Question
Reverse an array. Two approaches were submitted.

## Original submitted code — extra list
```python
a = [10, 20, 30, 40, 50]
rev=[]
for i in range(len(a)-1,-1,-1):
    rev.append(a[i])
print(rev)
```

## Original submitted code — two pointers / in-place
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
- Extra-list approach reads from the last index to the first and appends each value to a new list.
- Two-pointer approach swaps the left and right values, then moves both pointers toward the middle.
- The condition left < right prevents unnecessary middle-element swapping.

## Complexity
Extra-list: O(n) time and O(n) extra space.
In-place: O(n) time and O(1) extra space.
