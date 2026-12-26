# Problem 6 — Second Largest Distinct Element

## Question
Find the second-largest distinct value in an array.

## Original submitted code
```python
a = [10, 25, 7, 40, 15]
sortedlist=sorted(set(a))
print(sortedlist)
print(sortedlist[-2])
```

## Output
```text
[7, 10, 15, 25, 40]
25
```

## Explanation
- set(a) removes duplicates.
- sorted(...) arranges the distinct values.
- Index -2 selects the second-last value.

## Feedback
This is a valid approach when built-ins are allowed. It does not meet a no-sorting/no-set constraint. The optimal interview pattern is a single pass tracking the largest and second-largest distinct values; that alternative must be documented separately and not substituted for the original code.

## Complexity
Sorting approach: O(n log n) time; additional space depends on the set/sort implementation and input.
