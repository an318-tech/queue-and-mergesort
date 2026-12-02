"""Сортировка слиянием (MergeSort)"""


def merge_sort(arr):
    if len(arr) <= 1:
        return arr[:]

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)


def _merge(left, right):
    merged = []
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


if __name__ == "__main__":
    examples = [
        [38, 27, 43, 3, 9, 82, 10],
        [5, 1, 4, 2, 8],
        [1],
        [],
        [3, 3, 1, 2, 3],
    ]
    for data in examples:
        print(f"До сортировки:  {data}")
        print(f"После сортировки: {merge_sort(data)}")
        print()
