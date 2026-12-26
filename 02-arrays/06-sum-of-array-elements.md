# Sum of Array Elements

**Status:** Practised

## Problem
Find the total of all values. Example: `[10,20,30,40,50]` → `150`.

## My submitted code
```python
a = [10, 20, 30, 40, 50]
sum=0
for i in a:
    sum=sum+i
print(sum)
```

## Explanation
Start accumulator at zero, visit each value, add it to the accumulator, then print the total.

## Dry run
10 → 10; then 20 → 30; then 30 → 60; then 40 → 100; then 50 → 150.

## Review
Correct. Prefer variable name `total` instead of `sum`, because `sum` is a Python built-in function. This is only a naming suggestion; original code remains above.

## Complexity
Time O(n); auxiliary space O(1).

## Edge cases
Empty list gives 0; negative values and mixed signs.