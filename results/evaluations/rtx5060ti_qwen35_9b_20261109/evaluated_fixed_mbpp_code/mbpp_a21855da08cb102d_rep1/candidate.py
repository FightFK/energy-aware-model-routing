def is_monotonic(arr):
    if len(arr) <= 2:
        return True
    
    increasing = arr[1] >= arr[0]
    decreasing = arr[1] <= arr[0]
    
    for i in range(2, len(arr)):
        if arr[i] > arr[i-1]:
            if not decreasing:
                return False
        elif arr[i] < arr[i-1]:
            if not increasing:
                return False
    
    return True

assert is_Monotonic([6, 5, 4, 4]) == True
assert is_Monotonic([1, 2, 2, 3]) == True
assert is_Monotonic([1, 3, 2]) == False