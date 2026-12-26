# Time and Space Complexity Basics

**Status:** Introductory exposure; detailed revision pending

- **Time complexity:** How operation count grows as input size grows.
- **Space complexity:** How memory usage grows.
- **Auxiliary space:** Extra memory used by an algorithm, excluding input storage.

| Big-O | Growth | Example |
|---|---|---|
| O(1) | Constant | Index access |
| O(log n) | Logarithmic | Binary search |
| O(n) | Linear | One traversal |
| O(n log n) | Linearithmic | Efficient comparison sorting |
| O(n²) | Quadratic | Nested pairwise loops |
| O(2ⁿ) | Exponential | Some subset brute force |
| O(n!) | Factorial | Generate all permutations |

Big-O exact seconds nahi batata; input grow hone par work kis rate se badhta hai woh batata hai.

### Example
One loop over n values is O(n). Two nested loops each running n times are O(n²).

### Interview notes
State time and auxiliary space separately. Mention best/average/worst case where relevant. Do not confuse input storage with auxiliary space.

### Practice
1. Complexity of one loop?
2. Complexity of two nested loops?
3. Complexity of list index access?
4. Why is O(n) usually more scalable than O(n²)?