def count_smallest_frequency(arr):
    if not arr:
        return 0
    
    min_val = min(arr)
    return arr.count(min_val)

assert frequency_Of_Smallest(5,[1,2,3,4,3]) == 1
assert frequency_Of_Smallest(7,[3,1,2,5,6,2,3]) == 1
assert frequency_Of_Smallest(7,[3,3,6,3,7,4,9]) == 3