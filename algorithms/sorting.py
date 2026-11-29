"""Comparison-based sorting algorithms with asymptotic complexity notes."""
from __future__ import annotations


def merge_sort(items: list[int]) -> list[int]:
    """O(n log n) worst/average/best time, O(n) auxiliary space."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort(items: list[int]) -> list[int]:
    """Median-of-three QuickSort: O(n log n) average time."""
    if len(items) <= 1:
        return list(items)
    first, mid, last = items[0], items[len(items) // 2], items[-1]
    pivot = sorted((first, mid, last))[1]
    less = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    greater = [x for x in items if x > pivot]
    return quick_sort(less) + equal + quick_sort(greater)
