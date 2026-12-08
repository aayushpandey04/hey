
def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_idx = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j

        arr[i], arr[min_idx] = arr[min_idx], arr[i]

    return arr


def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


salaries = [45000.50, 32000.75, 58000.00, 27500.25, 61000.80, 49000.60, 53000.90]

sel_sorted = selection_sort(salaries.copy())
print("Selection Sort:", sel_sorted)

bub_sorted = bubble_sort(salaries.copy())
print("Bubble Sort   :", bub_sorted)

top5 = bub_sorted[-5:][::-1]

print("\nTop 5 Highest Salaries:")

for i, sal in enumerate(top5, 1):
    print(f"{i}. {sal}")
