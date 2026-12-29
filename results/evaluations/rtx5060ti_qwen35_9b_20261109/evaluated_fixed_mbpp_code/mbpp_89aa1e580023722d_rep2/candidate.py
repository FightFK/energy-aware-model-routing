def find_triplet_with_sum(arr, target):
    """
    Finds a triplet in the array that sums up to the target value.
    
    Args:
        arr (List[int]): List of integers.
        target (int): The target sum.
        
    Returns:
        List[int]: A list containing the triplet [a, b, c] if found, otherwise None.
    """
    arr.sort()
    n = len(arr)
    
    for i in range(n - 2):
        left = i + 1
        right = n - 1
        
        while left < right:
            current_sum = arr[i] + arr[left] + arr[right]
            
            if current_sum == target:
                return [arr[i], arr[left], arr[right]]
            elif current_sum < target:
                left += 1
            else:
                right -= 1
                
    return None

# Example usage:
if __name__ == "__main__":
    example_array = [-1, 0, 2, -2, 1]
    target_sum = 1
    result = find_triplet_with_sum(example_array, target_sum)
    if result:
        print(f"Triplet found: {result}")
    else:
        print("No triplet found.")

assert check_triplet([2, 7, 4, 0, 9, 5, 1, 3], 8, 6, 0) == True
assert check_triplet([1, 4, 5, 6, 7, 8, 5, 9], 8, 6, 0) == False
assert check_triplet([10, 4, 2, 3, 5], 5, 15, 0) == True