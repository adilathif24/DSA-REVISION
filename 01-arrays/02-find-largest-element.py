"""Problem 2 — Find the largest element without max().
My submitted code:
"""
a = [10, 25, 7, 40, 15]
largest=a[0]
for i in range(len(a)):
    if(a[i]>largest):
        largest=a[i]
print(largest)

"""
Output: 40
Logic: Assume the first element is largest; scan every index and update the candidate whenever a larger value is found.
Complexity: O(n) time, O(1) auxiliary space.
Review: Correct. Comparing the first element with itself is harmless.
"""