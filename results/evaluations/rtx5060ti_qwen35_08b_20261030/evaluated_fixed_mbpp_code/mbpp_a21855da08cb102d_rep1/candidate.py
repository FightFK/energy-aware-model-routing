def is_monotonic(arr):
    """
    Check if an array is monotonic (either non-decreasing or non-increasing).
    
    Parameters:
        arr (list of int/float): The input array to check.
    
    Returns:
        bool: True if the array is monotonic, False otherwise.
    """
    n = len(arr)
    if n == 0:
        return True
    
    # Check for non-decreasing property
    prev = arr[0]
    for x in arr[1:]:
        if x < prev:
            return False
        prev = x
    
    # Check for non-increasing property
    prev = arr[0]
    for x in arr[1:]:
        if x > prev:
            return False
        prev = x
    
    return True

# Example usage:
if __name__ == "__main__":
    test_cases = [
        [1, 2, 3],
        [3, 2, 1],
        [1, 1, 1],
        [],
        [5, 5, 5],
        [-1, -2, -3]
    ]
    
    for arr in test_cases:
        result = is_monotonic(arr)
        print(f"Array: {arr}, Monotonic: {result}")

assert is_Monotonic([6, 5, 4, 4]) == True
assert is_Monotonic([1, 2, 2, 3]) == True
assert is_Monotonic([1, 3, 2]) == False