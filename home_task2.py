import heapq


# Об'єднує відсортованні списки в один відсортований список.
# Використовуємо мін-купу для ефективності.
def merge_k_lists(lists):
    min_heap = []

    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(min_heap, (lst[0], lst, 0))

    merged_list = []
    while min_heap:
        val, lst, index = heapq.heappop(min_heap)
        merged_list.append(val)
        index += 1
        if index < len(lst):
            heapq.heappush(min_heap, (lst[index], lst, index))

    return merged_list


def main():
    lists = [
        [1, 4, 5],
        [1, 3, 4],
        [2, 6],
        [-10, -5, 0, 3, 5, 100]
    ]

    print(f"Вхідні списки: {lists}")
    merged = merge_k_lists(lists)
    print(f"Об'єднаний відсортований список: {merged}")


if __name__ == "__main__":
    main()
