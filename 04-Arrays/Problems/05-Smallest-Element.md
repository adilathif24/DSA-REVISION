# Problem 5: Find the Smallest Element

**Question:** Find the smallest element without using min().

**Input:** [10, 25, 7, 40, 15]  
**Output:** 7

## Direct Python option
~~~python
a = [10, 25, 7, 40, 15]
print(min(a))
~~~

## Loop solution
~~~python
a = [10, 25, 7, 40, 15]
smallest = a[0]
for i in range(len(a)):
    if a[i] < smallest:
        smallest = a[i]
print(smallest)
~~~

## Explanation
Assume the first value is smallest. Compare each value and update smallest whenever a lower value appears.

**Dry run:** 10 → 7 remains the smallest after scanning 25, 7, 40 and 15.

**Complexity:** O(n) time and O(1) auxiliary space for the loop solution.
