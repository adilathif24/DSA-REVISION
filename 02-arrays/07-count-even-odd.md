# Problem 07 — Count Even and Odd Elements

**Question:** Count how many values are even and how many are odd.

**Example:** `[10, 25, 7, 40, 15, 22, 8]` → Even: `4`, Odd: `3`.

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

Use the remainder operator. If `value % 2 == 0`, increment the even counter; otherwise increment the odd counter.

## Dry run

Even values: 10, 40, 22, 8 → 4.  
Odd values: 25, 7, 15 → 3.

## Complexity

- Time: O(n).
- Auxiliary space: O(1).

## Code review note

The code is correct. Python convention usually uses lowercase variable names such as `even_count` and `odd_count`.

## Interview follow-ups

1. Why does modulo 2 identify even numbers?
2. How would you count multiples of 3?
3. What should happen for an empty list?
