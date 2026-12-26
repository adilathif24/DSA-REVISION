# Pair Sum — Two Sum

## Question
Find two indices whose values add up to a target.

**Input:** [2, 7, 11, 15], target = 9 → **Output:** [0, 1]

## Python code — dictionary
```python
a = [2, 7, 11, 15]
target = 9
seen = {}
answer = None

for i, value in enumerate(a):
    needed = target - value
    if needed in seen:
        answer = [seen[needed], i]
        break
    seen[value] = i

print(answer)  # [0, 1]
```

## Explanation
For each value, calculate the complement needed to reach target. If it has already been seen, the pair is found. Otherwise store the current value and index.

**Complexity:** O(n) average time, O(n) space.

## Practice
[3, 2, 4], target=6 → [1, 2].
