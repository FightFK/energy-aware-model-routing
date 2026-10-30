def max_zero_one_diff(s: str) -> int:
    """
    Returns the maximum difference between the count of 0s and 1s 
    in any substring of the given binary string s.
    
    Approach: Transform '0' to +1 and '1' to -1, then find the maximum 
    subarray sum using Kadane's algorithm.
    """
    if not s:
        return 0

    # Convert string to list of integers: 0 -> 1, 1 -> -1
    nums = [1 if c == '0' else -1 for c in s]

    max_so_far = float('-inf')
    current_sum = 0

    for num in nums:
        current_sum += num
        max_so_far = max(max_so_far, current_sum)
        if current_sum < 0:
            current_sum = 0

    return max_so_far

assert find_length("11000010001", 11) == 6
assert find_length("10111", 5) == 1
assert find_length("11011101100101", 14) == 2 