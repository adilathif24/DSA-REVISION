# Problem 4: Find the Largest Element

**Question:** Find the largest value without using max().

**Input:** [10, 25, 7, 40, 15]  
**Output:** 40

## Python solution
~~~python
a = [10, 25, 7, 40, 15]
largest=a[0]
for i in range(len(a)):
    if(a[i]>largest):
        largest=a[i]
print(largest)
~~~

## Explanation
1. Assume the first element is the largest.
2. Visit each element.
3. If the current element is greater, update largest.
4. Print the final stored value.

## Dry run
Start largest = 10. It updates to 25, then to 40. Final answer: 40.

**Complexity:** O(n) time and O(1) auxiliary space.
