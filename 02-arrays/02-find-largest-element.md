# Find the Largest Element

**Status:** Practised

## Problem
Given a list, find its largest element. Example: `[10,25,7,40,15]` → `40`.

## My submitted code
```python
a = [10, 25, 7, 40, 15]
largest=a[0]
for i in range(len(a)):
    if(a[i]>largest):
        largest=a[i]
print(largest)
```

## Explanation
Initialise `largest` with the first value. Traverse every index. If the current value is greater, update `largest`. Print the final value.

## Dry run
| Current | Largest before | Largest after |
|---:|---:|---:|
| 10 | 10 | 10 |
| 25 | 10 | 25 |
| 7 | 25 | 25 |
| 40 | 25 | 40 |
| 15 | 40 | 40 |

## Complexity
Time O(n); auxiliary space O(1).

## Edge cases
One element, all negative values, duplicate maximum, empty list (this code raises IndexError).

## Interview answer
“I initialise the answer with the first element and scan once, updating it whenever I find a greater value. This takes O(n) time and O(1) auxiliary space.”