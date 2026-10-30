def max_increasing_subsequence_sum(nums, k):
    """
    Find the maximum sum of an increasing subsequence that:
    1. Ends at or before index i (inclusive)
    2. Includes the element at index k (where k > i)

    This is only possible if k <= len(nums). If k > len(nums), return -infinity.
    """
    n = len(nums)
    if k < 0 or k >= n:
        return float('-inf')

    # Precompute prefix maximums for each index j (1-based in logic, 0-based here)
    # prefix_max[j] = max sum of increasing subsequence ending at or before j
    prefix_max = [0.0] * n
    current_sum = 0.0
    for i in range(n):
        if nums[i] > current_sum:
            current_sum += nums[i]
        else:
            current_sum = max(current_sum, 0.0)
        prefix_max[i] = current_sum

    # Find the maximum sum among all valid increasing subsequences that include index k
    # and end at or before any index j < k.
    best = float('-inf')
    for i in range(k):
        if prefix_max[i] > best:
            best = prefix_max[i]

    return best

assert max_sum_increasing_subseq([1, 101, 2, 3, 100, 4, 5 ], 7, 4, 6) == 11
assert max_sum_increasing_subseq([1, 101, 2, 3, 100, 4, 5 ], 7, 2, 5) == 7
assert max_sum_increasing_subseq([11, 15, 19, 21, 26, 28, 31], 7, 2, 4) == 71