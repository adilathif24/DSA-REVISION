# Problem 8 — Sum of Array Elements

## Question
Calculate the sum of all elements using a loop.

## Original submitted code
```python
a = [10, 20, 30, 40, 50]
sum=0
for i in a:
    sum=sum+i
print(sum)
```

## Output
```text
150
```

## Explanation
- Start an accumulator at 0.
- Visit each element.
- Add the current element to the accumulator.
- Print the total after the loop.

## Improvement note
Using the name sum shadows Python's built-in sum() function. A clearer variable name is total. The submitted code is preserved unchanged above.

## Complexity
Time O(n), auxiliary space O(1).
