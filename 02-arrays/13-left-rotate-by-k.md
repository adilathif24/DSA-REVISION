# Left Rotate an Array by K Positions

**Status:** Learning — current checkpoint

## Problem
Rotate left by K positions. Example: `[10,20,30,40,50]`, K=2 → `[30,40,50,10,20]`.

## Intuition
One left rotation moves the first item to the end. Repeat K times. Reduce K using `k % len(a)` when the list is non-empty.

## Guided reference example — not my submitted code
```python
a = [10, 20, 30, 40, 50]
k = 2
if a:
    k = k % len(a)
    for _ in range(k):
        shifting = a[0]
        for i in range(1, len(a)):
            a[i - 1] = a[i]
        a[-1] = shifting
print(a)
```

## Dry run
Start: [10,20,30,40,50]  
After first shift: [20,30,40,50,10]  
After second shift: [30,40,50,10,20]

## Complexity
Repeated shifting: O(n × k) after normalising K; O(1) auxiliary space. Reversal method can achieve O(n) and is the next optimisation to learn.

## Edge cases
K=0, K=1, K=n, K>n, empty list, one item. Define behaviour for negative K if allowed.

## Next steps
1. Dry-run repeated shifting independently.
2. Learn reversal algorithm.
3. Derive right rotation by K.
4. Compare complexities in an interview explanation.