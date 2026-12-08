def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif target < arr[mid]:
            high = mid - 1
        else:
            low = mid + 1

    return -1


customer_ids = [1005, 1003, 1008, 1006, 1001]
target = 1006

result = linear_search(customer_ids, target)

if result != -1:
    print("Linear Search: ID found at index", result)
else:
    print("Linear Search: ID not found")

sorted_ids = sorted(customer_ids)
result = binary_search(sorted_ids, target)

if result != -1:
    print("Binary Search: ID found at index", result)
else:
    print("Binary Search: ID not found")
