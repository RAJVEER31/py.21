def find_largest(arr, index=0):
    if index == len(arr) - 1:
        return arr[index]
    max_in_rest = find_largest(arr, index + 1)
    return arr[index] if arr[index] > max_in_rest else max_in_rest

print("enter array elements separated by space:")
array = list(map(int, input().split()))
largest = find_largest(array)
print("The largest element in the array is:", largest)