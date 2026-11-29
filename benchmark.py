"""Empirical runtime comparison for sorting implementations."""
from __future__ import annotations
import random
import time
from algorithms.sorting import merge_sort, quick_sort


def main() -> None:
    print(f"{'N':>8} | {'MergeSort (ms)':>15} | {'QuickSort (ms)':>15}")
    print("-" * 44)
    for n in (1_000, 5_000, 20_000):
        sample = [random.randint(0, 100_000) for _ in range(n)]
        t0 = time.perf_counter()
        merge_sort(sample)
        ms_merge = (time.perf_counter() - t0) * 1000
        t1 = time.perf_counter()
        quick_sort(sample)
        ms_quick = (time.perf_counter() - t1) * 1000
        print(f"{n:>8} | {ms_merge:>15.2f} | {ms_quick:>15.2f}")


if __name__ == "__main__":
    main()
