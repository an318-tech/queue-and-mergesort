import random
import time

from merge_sort import merge_sort


def bubble_sort(arr):
    arr = arr[:]
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def measure_time(sort_func, data):
    start = time.perf_counter()
    sort_func(data)
    return time.perf_counter() - start


def main():
    random.seed(42)
    sizes = [10, 100, 1000, 5000]

    print(f"{'Длина':>7} | {'MergeSort, с':>13} | {'Пузырёк, с':>11} | "
          f"{'Во сколько раз медленнее':>25}")
    print("-" * 70)

    for size in sizes:
        data = [random.randint(0, 10000) for _ in range(size)]
        t_merge = measure_time(merge_sort, data)
        t_bubble = measure_time(bubble_sort, data)
        ratio = t_bubble / t_merge if t_merge > 0 else float("inf")
        print(f"{size:>7} | {t_merge:>13.6f} | {t_bubble:>11.6f} | "
              f"{ratio:>24.1f}x")


if __name__ == "__main__":
    main()
