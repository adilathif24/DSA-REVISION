# Problem 5 — Find the Smallest Element

## Question
Find the smallest element in an array without using min().

## Original submitted attempt
```python
print(min(a))
```

## Feedback
The result is correct, but it uses the built-in min() method. The exercise was intended to practise manual comparison and tracking.

## Logic to learn
Assume the first element is the smallest, compare every element with the current smallest, and update it when a smaller value is found.

## Complexity of the single-pass tracking approach
Time O(n), auxiliary space O(1).
