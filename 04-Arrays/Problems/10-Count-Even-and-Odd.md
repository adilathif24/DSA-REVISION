# Problem 10 — Count Even and Odd Numbers

## Question
Count how many array elements are even and how many are odd.

## Original submitted code
```python
a = [10, 25, 7, 40, 15, 22, 8]
Even=0
Odd=0
for i in range(len(a)):
    if(a[i]%2==0):
        Even+=1
    else:
        Odd+=1
print(Even,Odd)
```

## Output
```text
4 3
```

## Explanation
- A number is even when number % 2 == 0.
- Otherwise it is odd.
- Increment the matching counter for every element.

## Style note
Python convention uses lowercase variable names such as even and odd. The original names are preserved above.

## Complexity
Time O(n), auxiliary space O(1).
