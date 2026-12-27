def find_smallest_int(arr):
    small = arr[0]
    
    for num in arr:
        if num < small:
            small = num
    
    return small