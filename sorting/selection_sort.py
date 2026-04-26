import time
#In-place approach: Memory efficient (O(1) space).
def selection_sort(arr):
    for i in range(len(arr)):
        min=i
        for j in range(i+1,len(arr)):
            if arr[j]<arr[min]:
                min=j
        arr[i],arr[min]=arr[min],arr[i]
    return arr
arr=[i for i in range(100,-1,-1)]
start=time.time()
print(selection_sort(arr))
end=time.time() 
print(end-start)       

#Using pop(): uses more memory (O(n) space).
arr=[i for i in range(100,-1,-1)]
def find_min(arr):
    min=0
    for i in range(1,len(arr)):
        if arr[i]<arr[min]:
            min=i
    return min
def selection_sort2(arr):
    arr1=[]
    for i in range(len(arr)):
        arr1.append(arr.pop(find_min(arr)))
    return arr1
start=time.time()
print(selection_sort2(arr))
end=time.time() 
print(end-start) 
