# Python List Fundamentals

## What is a list?

A Python list is an ordered, mutable collection. It supports indexing, traversal, updating, and storing duplicate values.

## Indexing and updating

```python
a = [10, 25, 7, 40, 15]
print(a[0])       # first element
print(a[-1])      # last element
a[2] = 100        # update index 2
print(a)
```

## Traversal

```python
a = [10, 25, 7]
for value in a:
    print(value)
```

## List methods covered

| Method | Purpose |
|---|---|
| `append(x)` | Add one item at the end |
| `insert(i, x)` | Insert an item at an index |
| `extend(items)` | Add all items from an iterable |
| `remove(x)` | Remove the first matching value |
| `pop(i)` | Remove and return an item |
| `clear()` | Remove all items |
| `index(x)` | Find the first matching index |
| `count(x)` | Count occurrences |
| `sort()` | Sort the list in place |
| `reverse()` | Reverse the list in place |
| `copy()` | Make a shallow copy |

## Important distinctions

- `append([3, 4])` adds the whole list as one nested element.
- `extend([3, 4])` adds 3 and 4 as separate elements.
- `sort()` changes the original list; `sorted(a)` returns a new sorted list.
- `pop()` returns the removed item; `remove(value)` removes by value.

## Practice questions

1. Print the first and last elements.
2. Print all elements using a loop.
3. Update the value at index 2.
4. Add one value using append and multiple values using extend.
5. Remove an item by value and by index.
6. Count how many times a value appears.
7. Make a copy and explain the difference between a shallow copy and assignment.
