# Count Even and Odd Elements

**Status:** Practised

## Problem
Count even and odd values. Example: `[10,25,7,40,15,22,8]` → even 4, odd 3.

## My submitted code
```python
a = [10, 25, 7, 40, 15, 22, 8]
Even=0
Odd=0
for i in range(len(a)):
    if(a[i]%2==0):
        Even+=1
    else:
        Odd+=1
print(Even,Odd)
```

## Explanation
Initialise two counters. For each value, remainder 0 means even; otherwise increment odd.

## Review
Logic is correct. Python naming convention prefers `even_count` and `odd_count`; this is a style note only.

## Complexity
Time O(n); auxiliary space O(1).

## Edge cases
Empty list, all even, all odd, negatives, zero (zero is even).

## Interview follow-up
How would you count frequency of each distinct value?