def max_diff_ones_zeros(s: str) -> int:
    """
    Find the maximum difference between the number of 0s and number of 1s 
    in any substring of the given binary string.
    
    We treat '0' as +1 and '1' as -1. The problem becomes finding the maximum
    subarray sum (Kadane's algorithm) on the transformed array.
    
    Args:
        s: A binary string consisting of '0's and '1's.
        
    Returns:
        The maximum difference (count of 0s - count of 1s) in any substring.
    """
    if not s:
        return 0
    
    # Transform the string: '0' -> +1, '1' -> -1
    transformed = [1 if char == '0' else -1 for char in s]
    
    max_so_far = float('-inf')
    current_sum = 0
    
    for num in transformed:
        current_sum += num
        if current_sum > max_so_far:
            max_so_far = current_sum
        if current_sum < 0:
            current_sum = 0
            
    return max_so_far

# Example usage:
if __name__ == "__main__":
    test_cases = ["110", "1010", "000", "111", ""]
    for tc in test_cases:
        print(f"Input: '{tc}' -> Output: {max_diff_ones_zeros(tc)}")

assert find_length("11000010001", 11) == 6
assert find_length("10111", 5) == 1
assert find_length("11011101100101", 14) == 2 