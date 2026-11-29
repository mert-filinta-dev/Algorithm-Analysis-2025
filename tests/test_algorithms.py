from algorithms.sorting import merge_sort, quick_sort
from algorithms.graphs import bfs_order, dijkstra
from algorithms.dp import knapsack_01, longest_common_subsequence


def test_sorting_matches_builtin():
    data = [42, -5, 17, 0, 17, 99, 3, -12]
    expected = sorted(data)
    assert merge_sort(data) == expected
    assert quick_sort(data) == expected


def test_graph_algorithms():
    unweighted = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    assert bfs_order(unweighted, "A") == ["A", "B", "C", "D"]

    weighted = {
        "A": [("B", 2.0), ("C", 5.0)],
        "B": [("C", 1.0), ("D", 4.0)],
        "C": [("D", 1.0)],
        "D": [],
    }
    dist = dijkstra(weighted, "A")
    assert dist == {"A": 0.0, "B": 2.0, "C": 3.0, "D": 4.0}


def test_dynamic_programming():
    assert knapsack_01([2, 3, 4, 5], [3, 4, 5, 8], 5) == 8
    assert longest_common_subsequence("ABCBDAB", "BDCABA") == 4
