# Problem 14: Right Rotate by One

**Question:** Move the last element to the first position and shift all other elements one place right.

**Input:** [10, 20, 30, 40, 50]  
**Output:** [50, 10, 20, 30, 40]

## Python solution
~~~python
a = [10, 20, 30, 40, 50]
if a:
    last = a[-1]
    for i in range(len(a) - 1, 0, -1):
        a[i] = a[i - 1]
    a[0] = last
print(a)
~~~

## Explanation
Save the last value first. Move from right to left so values are not overwritten before they are copied. Put the saved value at index 0.

## Dry run
Save 50. Shift 40 to index 4, 30 to index 3, 20 to index 2, 10 to index 1. Put 50 at index 0.

**Complexity:** O(n) time, O(1) auxiliary space.  
**Edge case:** Empty list remains empty; one-element list remains unchanged.
