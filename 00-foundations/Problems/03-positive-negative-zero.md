# Problem 3: Positive, Negative or Zero

**Question:** Classify an integer as positive, negative or zero.  
**Input:** -7 | **Output:** Negative

~~~python
n = -7
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")
~~~

**Dry run:** -7 > 0 is false; -7 < 0 is true; print Negative.

**Complexity:** O(1) time, O(1) space. Test positive, negative and zero inputs.
