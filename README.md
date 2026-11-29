# Algorithm-Analysis-2025

Clean reference implementations, complexity notes, and empirical benchmarks for Computer Engineering algorithm analysis coursework in pure Python.

## Implemented Modules

| Module | Algorithms | Time Complexity | Space |
| :--- | :--- | :--- | :--- |
| `algorithms/sorting.py` | Merge Sort, Median-of-Three QuickSort | $O(n \log n)$ avg | $O(n)$ |
| `algorithms/graphs.py` | Breadth-First Search (BFS), Dijkstra Shortest Path | $O((V + E) \log V)$ | $O(V)$ |
| `algorithms/dp.py` | 0/1 Knapsack (space-optimized), Longest Common Subsequence | $O(n \cdot W)$ / $O(nm)$ | $O(W)$ / $O(m)$ |

## Usage & Tests

```bash
python benchmark.py
pytest -q
```

## License
Released under the [MIT License](LICENSE).
