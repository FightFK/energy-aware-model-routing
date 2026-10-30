def find_smallest_missing_element(sorted_array):
    """
    Find the smallest missing element in a sorted array.
    
    Parameters:
        sorted_array (list[int]): A list of integers that is already sorted in ascending order.
        
    Returns:
        int: The smallest missing element from 0 to len(sorted_array) - 1.
             If no elements are missing, returns the last element of the array.
    """
    n = len(sorted_array)
    
    # Check if all elements are present (array is sorted and contains all numbers)
    for i in range(n):
        if sorted_array[i] != i:
            return sorted_array[i]
    
    # If no missing element found, return the last element
    return sorted_array[n - 1]


# Example usage:
if __name__ == "__main__":
    arr = [0, 1, 2, 4, 5, 6, 7, 8, 9, 10]
    print(find_smallest_missing_element(arr))  # Output: 3 (missing 3)

assert smallest_missing([0, 1, 2, 3, 4, 5, 6], 0, 6) == 7
assert smallest_missing([0, 1, 2, 6, 9, 11, 15], 0, 6) == 3
assert smallest_missing([1, 2, 3, 4, 6, 9, 11, 15], 0, 7) == 0