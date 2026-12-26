# Problem 1: First and Last Element

**Question:** Given a list, print the first element, last element and last valid index.

**Input:** [10, 25, 7, 40, 15]  
**Output:** First = 10, Last = 15, Last index = 4

## Python solution
~~~python
a = [10, 25, 7, 40, 15]
if a:
    print(a[0])
    print(a[-1])
    print(len(a) - 1)
else:
    print("List is empty")
~~~

## Explanation
- a[0] accesses the first element.
- a[-1] accesses the last element.
- len(a) - 1 calculates the last valid positive index.
- Check for an empty list before indexing.

**Complexity:** O(1) time and O(1) auxiliary space.
