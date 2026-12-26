# Array and Python List Fundamentals

**Status:** Studied

- **Index:** Position of an element; Python indexing starts at 0.
- **Length:** Number of elements, returned by `len(a)`.
- **Traversal:** Visiting elements one by one.
- **Update:** Assigning a new value at an index.
- **Negative indexing:** `a[-1]` is the last element.

### Example
```python
a = [10, 25, 7, 40, 15]
print(a[0])
print(a[-1])
print(len(a))
for value in a:
    print(value)
a[2] = 100
print(a)
```

### List methods studied
| Method | Purpose |
|---|---|
| append(x) | Add one item at end |
| insert(i,x) | Insert at index |
| extend(items) | Add multiple items |
| remove(x) | Remove first matching value |
| pop(i) | Remove and return item |
| clear() | Remove all items |
| index(x) | First matching index |
| count(x) | Count occurrences |
| sort() | Sort in place |
| reverse() | Reverse in place |
| copy() | Shallow copy |

`sort()` changes the existing list; `sorted(a)` returns a new sorted list. A set removes duplicates but is not a substitute for preserving sequence order.

### Practice
1. Print first and last elements.
2. Print all elements using a loop.
3. Update index 2.
4. Explain append vs extend.