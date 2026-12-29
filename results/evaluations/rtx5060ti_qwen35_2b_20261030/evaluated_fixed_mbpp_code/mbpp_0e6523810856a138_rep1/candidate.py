def min_in_rotated_sorted(arr):
    if not arr or len(arr) == 1:
        return arr[0]
    
    left, right = 0, len(arr) - 1
    
    while left < right:
        mid = (left + right) // 2
        if arr[mid] > arr[right]:
            # The minimum is in the right half
            left = mid + 1
        else:
            # The minimum is at mid or to the left
            right = mid
    
    return arr[left]

assert find_Min([1,2,3,4,5],0,4) == 1
assert find_Min([4,6,8],0,2) == 4
assert find_Min([2,3,5,7,9],0,4) == 2