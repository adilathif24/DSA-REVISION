# Right Rotate by K — Repeated Shifting

## Question
Move the last K elements to the front while preserving their order.

**Input:** [10, 20, 30, 40, 50], k=2 → **Output:** [40, 50, 10, 20, 30]

## Python code — repeated one-position shifts
```python
a = [10, 20, 30, 40, 50]
k = 2

if a:
    k %= len(a)
    for _ in range(k):
        last = a[-1]
        for i in range(len(a) - 1, 0, -1):
            a[i] = a[i - 1]
        a[0] = last

print(a)  # [40, 50, 10, 20, 30]
```

## Explanation
Save the last element, shift all earlier elements one position right, and put the saved value at index 0. Repeat k times. Modulo handles k greater than the array length.

**Complexity:** O(n × k) time, O(1) extra space.

## Next improvement
The reversal method performs the rotation in O(n) time and O(1) extra space.
