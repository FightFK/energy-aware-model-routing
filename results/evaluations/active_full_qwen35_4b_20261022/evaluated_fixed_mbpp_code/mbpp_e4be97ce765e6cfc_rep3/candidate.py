def find_frequency_of_largest_value(arr):
    if not arr:
        return 0
    
    max_val = max(arr)
    frequency = arr.count(max_val)
    return frequency

assert frequency_Of_Largest(5,[1,2,3,4,4]) == 2
assert frequency_Of_Largest(3,[5,6,5]) == 1
assert frequency_Of_Largest(4,[2,7,7,7]) == 3