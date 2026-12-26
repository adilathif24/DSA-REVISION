# Problem 6: Second Largest Distinct Element

**Question:** Find the second-largest distinct value in an array.

**Input:** [10, 25, 7, 40, 15]  
**Output:** 25

## Approach 1: Sorting and set
~~~python
a = [10, 25, 7, 40, 15]
sortedlist=sorted(set(a))
print(sortedlist)
print(sortedlist[-2])
~~~

## Approach 2: One-pass tracking
~~~python
a = [10, 25, 7, 40, 15]
largest = float("-inf")
second_largest = float("-inf")

for value in a:
    if value > largest:
        second_largest = largest
        largest = value
    elif value > second_largest and value != largest:
        second_largest = value

if second_largest == float("-inf"):
    print("No second-largest distinct value")
else:
    print(second_largest)
~~~

## Explanation
The sorting approach removes duplicates and sorts the values, then selects the second-last value. The one-pass approach keeps the largest and second-largest distinct values while scanning once.

**Complexity:** Sorting approach O(n log n) time. One-pass approach O(n) time and O(1) auxiliary space.

**Edge cases:** Empty list, one distinct value, repeated maximum, negative values.
