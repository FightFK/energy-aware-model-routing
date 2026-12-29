def find_missing_number(sorted_array):
    """
    Finds the missing number in a sorted array of integers where exactly one number is missing.
    The array should contain consecutive integers starting from some value n, with one gap.
    
    Args:
        sorted_array (list): A sorted list of integers with exactly one missing number.
        
    Returns:
        int: The missing number.
        
    Raises:
        ValueError: If the input is invalid or no missing number is found.
    """
    if not sorted_array or len(sorted_array) < 2:
        raise ValueError("Array must contain at least two elements to find a missing number.")
    
    start = sorted_array[0]
    end = sorted_array[-1]
    
    # Calculate expected sum if no number was missing
    expected_sum = (start + end) * (end - start + 2) // 2
    
    # Calculate actual sum of the array
    actual_sum = sum(sorted_array)
    
    # The difference is the missing number
    return expected_sum - actual_sum

# Example usage:
if __name__ == "__main__":
    arr = [1, 2, 4, 5]
    print(find_missing_number(arr))  # Output: 3

assert find_missing([1,2,3,5],4) == 4
assert find_missing([1,3,4,5],4) == 2
assert find_missing([1,2,3,5,6,7],5) == 4