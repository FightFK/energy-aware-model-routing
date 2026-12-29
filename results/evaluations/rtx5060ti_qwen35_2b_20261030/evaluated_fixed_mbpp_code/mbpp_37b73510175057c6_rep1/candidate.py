def find_frequency_of_smallest_value(arr):
    if not arr:
        return 0
    
    min_val = min(arr)
    count = sum(1 for x in arr if x == min_val)
    return count

assert frequency_Of_Smallest(5,[1,2,3,4,3]) == 1
assert frequency_Of_Smallest(7,[3,1,2,5,6,2,3]) == 1
assert frequency_Of_Smallest(7,[3,3,6,3,7,4,9]) == 3