# Python List Methods

A list stores an ordered, mutable sequence of values.

~~~python
a = [10, 20, 30]
a.append(40)          # add one value
a.insert(1, 15)       # insert at index 1
a.extend([50, 60])    # add multiple values
a.remove(20)          # remove first matching value
last = a.pop()        # remove and return last value
position = a.index(30)
frequency = a.count(10)
a.sort()
a.reverse()
b = a.copy()
~~~

## Methods at a glance

| Method | Purpose |
|---|---|
| append(x) | Add one item at the end |
| insert(i, x) | Insert at an index |
| extend(items) | Add multiple items |
| remove(x) | Remove first matching value |
| pop(i) | Remove and return an item |
| clear() | Remove all items |
| index(x) | Find first matching index |
| count(x) | Count occurrences |
| sort() | Sort the same list |
| reverse() | Reverse the same list |
| copy() | Make a shallow copy |

**Important:** sort() and reverse() modify the existing list. sorted(a) returns a new sorted list. A set removes duplicates but does not represent an ordered-array solution.
