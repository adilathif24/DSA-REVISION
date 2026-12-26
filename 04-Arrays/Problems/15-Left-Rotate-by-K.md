# Problem 15: Left Rotate by K

**Question:** Rotate an array to the left by K positions.

**Input:** a = [10, 20, 30, 40, 50], k = 2  
**Output:** [30, 40, 50, 10, 20]

## Approach 1: Repeated one-position shifting
~~~python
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
~~~

## Logic
One left rotation saves the first element, shifts every next element one place left, then places the saved element at the end. Repeat this K times. Using k % len(a) handles K larger than the array length.

## Dry run
Start: [10, 20, 30, 40, 50]  
After 1 left shift: [20, 30, 40, 50, 10]  
After 2 left shifts: [30, 40, 50, 10, 20]

**Complexity:** O(n × k) time, O(1) auxiliary space.

## Next improvement
Learn the reversal algorithm to achieve O(n) time and O(1) auxiliary space. Then apply the same idea to right rotation.
