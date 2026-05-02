import timeit
import random

from insertion_sort import insertion_sort
from merge_sort import merge_sort
from timsort_test import timsort_sorted, timsort_sort
from gen import generate_data


def measure(func, data):
    return min(timeit.repeat(
        lambda: func(data),
        number=10,
        repeat=5
    ))

sizes = [100, 1000, 10000]

for n in sizes:
    datasets = generate_data(n)

    print(f"\n=== n = {n} ===")

    for name, data in datasets.items():
        t_ins = measure(insertion_sort, data)
        t_merge = measure(merge_sort, data)
        t_tim_sort = measure(timsort_sort, data)
        t_tim_sorted = measure(timsort_sorted, data)

        print(f"\n{name}:")
        print(f"insertion: {t_ins}")
        print(f"merge: {t_merge}")
        print(f"timsort_sort: {t_tim_sort}")
        print(f"timsort_sorted: {t_tim_sorted}")