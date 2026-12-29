def is_monotonic(arr):
    if len(arr) <= 1:
        return True
    
    first = arr[0]
    for i in range(1, len(arr)):
        if arr[i] < first:
            return False
        elif arr[i] > first:
            return False
    return True

assert is_Monotonic([6, 5, 4, 4]) == True
assert is_Monotonic([1, 2, 2, 3]) == True
assert is_Monotonic([1, 3, 2]) == False