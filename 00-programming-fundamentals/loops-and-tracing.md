# Loops and Code Tracing

## Core idea

A loop repeats a block of code. Use a `for` loop when iterating over a sequence or range, and a `while` loop when repetition depends on a condition.

## What to practise

1. Trace the loop variable on every iteration.
2. Track how variables change after each statement.
3. Identify the first and last values produced by `range()`.
4. Recognize off-by-one errors.
5. Dry-run nested loops using a small input.

## Example — Print numbers from 1 to 5

```python
for i in range(1, 6):
    print(i)
```

**Dry run:** `i` takes the values 1, 2, 3, 4, 5. The stop value 6 is excluded.

**Output:**
```text
1
2
3
4
5
```

## Practice questions

1. Print numbers from 1 to 10.
2. Print all even numbers from 2 to 20.
3. Find the sum of numbers from 1 to n.
4. Count how many digits an integer contains.
5. Reverse the digits of an integer.
6. Print a multiplication table.
7. Trace a nested loop and count its total iterations.

## Complexity reminder

If a loop runs n times and each iteration performs constant work, its time complexity is O(n). Two nested loops that each run n times commonly perform O(n²) work.
