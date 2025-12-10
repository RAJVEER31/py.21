def is_sorted(arr, index=0):
    if index == len(arr) - 1:
        return True
    if arr[index] > arr[index + 1]:
        return False
    return is_sorted(arr, index + 1)

print("enter array elements separated by space:")
array = list(map(int, input().split()))
if is_sorted(array):
    print("The array is sorted.")
else:
    print("The array is not sorted.")