import time
def bubble_sort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

arr = [i for i in range(100, -1, -1)]
start=time.time()
print(bubble_sort(arr))
end=time.time()
print(f"It takes {end-start} seconds")








