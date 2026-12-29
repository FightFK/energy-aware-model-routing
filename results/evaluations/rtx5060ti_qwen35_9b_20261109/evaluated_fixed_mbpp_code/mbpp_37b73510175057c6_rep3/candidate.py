def frequency_of_smallest(arr):
    if not arr:
        return 0
    
    min_value = arr[0]
    count = 1
    
    for num in arr[1:]:
        if num < min_value:
            min_value = num
            count = 1
        elif num == min_value:
            count += 1
            
    return count

# Example usage:
# print(frequency_of_smallest([3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 0])) # Output: 1 (smallest is 0)
# print(frequency_of_smallest([2, 2, 3, 2, 1, 2, 1])) # Output: 2 (smallest is 1, appears twice)

assert frequency_Of_Smallest(5,[1,2,3,4,3]) == 1
assert frequency_Of_Smallest(7,[3,1,2,5,6,2,3]) == 1
assert frequency_Of_Smallest(7,[3,3,6,3,7,4,9]) == 3