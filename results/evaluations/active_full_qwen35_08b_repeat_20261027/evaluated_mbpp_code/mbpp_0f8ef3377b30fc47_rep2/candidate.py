def max_substring_ones_and_zeros(s):
    """
    Find the maximum difference between the count of '0's and '1's 
    in any contiguous sub-string of s.
    
    Args:
        s (str): A binary string consisting only of '0' and '1'.
        
    Returns:
        int: The maximum difference between 0s and 1s in any sub-string.
    """
    if not s:
        return 0
    
    n = len(s)
    
    # Initialize the maximum difference seen so far
    max_diff = 0
    
    # Count zeros and ones for each position
    zero_count = [0] * (n + 1)
    one_count = [0] * (n + 1)
    
    for i in range(n):
        if s[i] == '0':
            zero_count[i + 1] += 1
        else:
            one_count[i + 1] += 1
    
    # Calculate the difference at each position and track the maximum
    max_diff = 0
    for i in range(n):
        diff = zero_count[i + 1] - one_count[i + 1]
        if diff > max_diff:
            max_diff = diff
            
    return max_diff

# Example usage:
if __name__ == "__main__":
    s = "011001"
    result = max_substring_ones_and_zeros(s)
    print(f"The maximum difference is: {result}")

assert find_length("11000010001", 11) == 6
assert find_length("10111", 5) == 1
assert find_length("11011101100101", 14) == 2 