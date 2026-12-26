# Problem 12 — Left Rotate an Array by K Positions

**Question:** Rotate a list left by K positions.

**Example:** `[10, 20, 30, 40, 50]`, K = 2 → `[30, 40, 50, 10, 20]`.

## Learning status

This is the current topic being learned. The repeated-shift approach below is a teaching reference, not a submitted personal solution.

## Understand the logic first

A left rotation by one moves the first element to the end. A left rotation by two repeats that operation twice.

For a list of length n, rotations larger than n can be reduced using `k % n`.

## Reference code — repeated one-position rotation

```python
a = [10, 20, 30, 40, 50]
k = 2
if a:
    k = k % len(a)
    for _ in range(k):
        shifting = a[0]
        for i in range(1, len(a)):
            a[i-1] = a[i]
        a[-1] = shifting
print(a)
```

## Dry run

Start: `[10, 20, 30, 40, 50]`  
After first left shift: `[20, 30, 40, 50, 10]`  
After second left shift: `[30, 40, 50, 10, 20]`

## Complexity

- Time: O(n × k) for repeated shifts after reducing k modulo n.
- Auxiliary space: O(1).

## Edge cases

K = 0, K = 1, K = n, K greater than n, empty list, and one-element list.

## Next optimization

Learn the reversal algorithm to achieve O(n) time and O(1) auxiliary space. Then practise right rotation by K.

## Interview follow-ups

1. Why use `k % len(a)`?
2. What happens when K equals the array length?
3. Compare repeated shifting with the reversal algorithm.
