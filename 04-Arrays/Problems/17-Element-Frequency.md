# Frequency of Each Array Element

## Question
Count how many times each value occurs.

**Input:** [1, 2, 2, 3, 1, 2] → **Output:** {1: 2, 2: 3, 3: 1}

## Python code — dictionary
```python
a = [1, 2, 2, 3, 1, 2]
frequency = {}

for value in a:
    if value in frequency:
        frequency[value] += 1
    else:
        frequency[value] = 1

print(frequency)  # {1: 2, 2: 3, 3: 1}
```

## Explanation
For each element, create its count as 1 if it is new; otherwise increment the existing count.

**Complexity:** O(n) average time, O(k) space for k distinct values.

## Practice
[4, 4, 5, 5, 5] → {4: 2, 5: 3}.
