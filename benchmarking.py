import time
import random
import sys

sys.setrecursionlimit(20000)


def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


def benchmark(sort_function, data, label):
    data_copy = data.copy()
    start = time.perf_counter()
    sort_function(data_copy)
    end = time.perf_counter()
    elapsed = end - start
    print(f"{label}: {elapsed:.6f} seconds")


if __name__ == "__main__":
    datasets = {
        "Small (100)": 100,
        "Medium (1000)": 1000,
        "Large (5000)": 5000
    }

    for name, size in datasets.items():
        print(f"\n--- Testing {name} ---")
        numbers = [random.randint(0, 10000) for _ in range(size)]

        benchmark(bubble_sort, numbers, "Bubble Sort")
        benchmark(quick_sort, numbers, "Quick Sort")