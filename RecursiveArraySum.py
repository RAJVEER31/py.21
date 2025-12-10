def recursive_sum(arr, index=0):
    if index == len(arr):
        return 0
    return arr[index] + recursive_sum(arr, index + 1)
print("enter array elements separated by space:")
array = list(map(int, input().split()))
total = recursive_sum(array)
print("The total sum of the array elements is:", total)