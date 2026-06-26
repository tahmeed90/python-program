def binary_search(arr,x):
    low = 0
    high = len(arr)-1

    while low<=high:
        mid = (low+high)//2

        if arr[mid] == x:
            return mid
        elif arr[mid]<x:
            low = mid+1
        else :
            high = mid-1
    return -1

arr = [10, 20, 30, 40, 50, 60, 70]
x = int(input("Enter element to search: "))

result = binary_search(arr, x)

if result != -1:
    print("Element found at index", result)
else:
    print("Element not found")