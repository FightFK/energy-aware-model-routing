def max_diff_ones_zeros(s: str) -> int:
    """
    Find the maximum difference between the number of 0s and number of 1s 
    in any contiguous substring of s.

    Returns:
        int: Maximum (count of 0s - count of 1s) found in any substring.
             If all substrings have equal counts, returns 0.
    """
    n = len(s)
    if n == 0:
        return 0

    max_diff = 0
    current_diff = 0

    # Iterate over all possible starting positions
    for start in range(n):
        count_ones = 0
        count_zeros = 0

        for end in range(start, n):
            if s[end] == '1':
                count_ones += 1
            else:
                count_zeros += 1

            diff = count_zeros - count_ones
            if diff > max_diff:
                max_diff = diff
            current_diff = diff

    return max_diff

assert find_length("11000010001", 11) == 6
assert find_length("10111", 5) == 1
assert find_length("11011101100101", 14) == 2 