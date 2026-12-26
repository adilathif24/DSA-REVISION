# Problem 13 — Left Rotate by One

## Question
Move the first element to the end and shift every other element one position left.

## Original submitted code
```python
a = [10, 20, 30, 40, 50]
shifting=a[0]
for i in range(1,len(a)):
    a[i-1]=a[i]
    a[-1]=shifting
print(a)
```

## Output
```text
[20, 30, 40, 50, 10]
```

## Explanation
- Save the first element before shifting.
- Copy each next element into the previous position.
- Put the saved first element at the last index.

## Improvement note
The assignment a[-1]=shifting is inside the loop in the submitted version. It still produces the correct result, but it is clearer and avoids repeated work to place that assignment once after the loop. The original code remains unchanged above.

## Complexity
Time O(n), auxiliary space O(1).
