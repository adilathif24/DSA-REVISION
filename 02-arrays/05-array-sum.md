# Problem 05 — Sum of Array Elements

**Question:** Find the sum of all values in a list.

**Example:** `[10, 20, 30, 40, 50]` → `150`

## My submitted code

```python
a = [10, 20, 30, 40, 50]
sum=0
for i in a:
    sum=sum+i
print(sum)
```

## Explanation

Start a running total at zero. Visit each value and add it to the total.

**Dry run:** 0 → 10 → 30 → 60 → 100 → 150.

## Complexity

- Time: O(n).
- Auxiliary space: O(1).

## Code review note

The submitted code is correct. In new code, prefer naming the variable `total` rather than `sum`, because `sum` is also a Python built-in function.

## Edge cases

Empty list gives 0; negative values are included normally.

## Interview follow-ups

1. Why does the total start at zero?
2. What is the result for an empty list?
3. Can prefix sums help answer repeated range-sum queries?
