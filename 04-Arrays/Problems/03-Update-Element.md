# Problem 3: Update an Element by Index

**Question:** Update the value at index 2 to 99.

**Input:** [10, 20, 30, 40, 50]  
**Output:** [10, 20, 99, 40, 50]

## Python solution
~~~python
a = [10, 20, 30, 40, 50]
a[2] = 99
print(a)
~~~

## Explanation
- Indexing starts at 0, so index 2 refers to the third element.
- Assignment changes the value stored at that index.
- The list is modified in place.

**Complexity:** O(1) time and O(1) auxiliary space.
