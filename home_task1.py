import timeit
import random


# 1. Реалізація сортування вставками (Insertion Sort)
def insertion_sort(arr: list) -> list:
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


# 2. Реалізація сортування злиттям (Merge Sort)
def merge_sort(arr: list):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return merge(merge_sort(left_half), merge_sort(right_half))


def merge(left: list, right: list) -> list:
    merged = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])

    return merged


def get_random_array(length):
    return [random.randint(0, 10000) for _ in range(length)]


def main():
    sizes = [100, 1000, 5000]

    print("-" * 60)
    print(f"{'Алгоритм':<20} | {'Розмір масиву':<15} | {'Час виконання (sec)':<15}")
    print("-" * 60)

    for size in sizes:
        data = get_random_array(size)

        # Вимірюємо Insertion Sort
        t_insert = timeit.timeit(lambda: insertion_sort(data[:]), number=5)
        print(f"{'Insertion Sort':<20} | {size:<15} | {t_insert:.5f}")

        # Вимірюємо Merge Sort
        t_merge = timeit.timeit(lambda: merge_sort(data[:]), number=5)
        print(f"{'Merge Sort':<20} | {size:<15} | {t_merge:.5f}")

        # Вимірюємо вубудований sorted (Timsort)
        t_timsort = timeit.timeit(lambda: sorted(data[:]), number=5)
        print(f"{'Timsort (Built-in)':<20} | {size:<15} | {t_timsort:.5f}")

        print("-" * 60)


if __name__ == "__main__":
    main()
