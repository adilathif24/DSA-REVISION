# Problem 2: Traverse and Print All Elements

**Question:** Print every element of a list using a loop.

**Input:** [10, 25, 7, 40, 15]  
**Output:** 10 25 7 40 15

## Approach 1: Loop through values
~~~python
a = [10, 25, 7, 40, 15]
for value in a:
    print(value)
~~~

## Approach 2: Loop through indexes
~~~python
a = [10, 25, 7, 40, 15]
for i in range(len(a)):
    print(a[i])
~~~

## Explanation
Traversal means visiting each element once. The first loop gives each value directly; the second gives each index and accesses its value.

**Complexity:** O(n) time and O(1) auxiliary space.
