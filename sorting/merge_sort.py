def merge_sort(arr):
    n=len(arr)
    if n<2:
        return arr
    mid=n//2
    left=arr[:mid]
    right=arr[mid:]
    left=merge_sort(left)
    right=merge_sort(right)

    return marge(left,right)
def marge(left,right):
    i=j=0
    result=[]
    while i<len(left)and j<len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result
arr=[i for i in range(10,-1,-1)]
print(merge_sort(arr))


