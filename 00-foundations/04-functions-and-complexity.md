# Functions and Complexity Basics

## Functions

A function is a reusable block of code. Parameters receive input; return sends a result back to the caller.

~~~python
def add(a, b):
    result = a + b
    return result

answer = add(4, 6)
print(answer)  # 10
~~~

## Dry run
- Call add(4, 6).
- a = 4 and b = 6.
- result = 10.
- return 10 sends the value back.
- answer stores 10.

## Complexity introduction

- O(1): work does not grow with input size.
- O(n): one pass through n values.
- O(n²): nested loops may compare every pair.
- O(log n): the problem size is repeatedly reduced, as in binary search.
- O(n log n): common efficient sorting complexity.

~~~python
# O(n): one loop
a = [2, 4, 6, 8]
for value in a:
    print(value)
~~~

~~~python
# O(n^2): nested loops
a = [2, 4, 6]
for i in range(len(a)):
    for j in range(len(a)):
        print(a[i], a[j])
~~~

**Interview tip:** Explain how the number of operations changes when input size doubles. Also distinguish auxiliary space from the input array itself.
