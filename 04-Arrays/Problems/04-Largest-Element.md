# Problem 4 — Find the Largest Element

## Question
Given an array, find the largest value without using max().

## Original submitted code
```python
a = [10, 25, 7, 40, 15]
largest=a[0]
for i in range(len(a)):
    if(a[i]>largest):
        largest=a[i]
print(largest)
```

## Explanation
1. Assume the first element is the largest.
2. Visit each element.
3. If the current element is greater, update largest.
4. Print the final stored value.

## Dry run
Start largest = 10. Compare 10, 25, 7, 40, 15. The value updates to 25, then 40. Final answer: 40.

## Complexity
Time O(n), auxiliary space O(1).

## Interview note
This is a single-pass min/max tracking pattern.
