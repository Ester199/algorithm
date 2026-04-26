def quick_sort(arr):
    n=len(arr)
    if n<2:
        return arr
    pivot = arr[n//2]
    left = [i for i in arr if i<pivot]
    mid=[i for i in arr if i==pivot]
    right=[i for i in arr if i>pivot]
    return quick_sort(left)+mid+quick_sort(right)
print(quick_sort([8,2,1,9,1,5,3,6]))

