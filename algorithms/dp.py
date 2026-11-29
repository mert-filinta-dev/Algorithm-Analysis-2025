"""Classic dynamic programming problems with bottom-up tabulation."""
from __future__ import annotations


def knapsack_01(weights: list[int], values: list[int], capacity: int) -> int:
    """0/1 Knapsack in O(n * W) time and O(W) space."""
    dp = [0] * (capacity + 1)
    for w, val in zip(weights, values):
        for cap in range(capacity, w - 1, -1):
            dp[cap] = max(dp[cap], dp[cap - w] + val)
    return dp[capacity]


def longest_common_subsequence(a: str, b: str) -> int:
    """Length of LCS between strings a and b in O(|a| * |b|) time."""
    prev = [0] * (len(b) + 1)
    for ch_a in a:
        curr = [0] * (len(b) + 1)
        for j, ch_b in enumerate(b, start=1):
            curr[j] = prev[j - 1] + 1 if ch_a == ch_b else max(prev[j], curr[j - 1])
        prev = curr
    return prev[-1]
