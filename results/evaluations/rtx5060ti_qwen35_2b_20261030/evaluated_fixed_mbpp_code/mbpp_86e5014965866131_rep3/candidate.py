def find_missing_number(sorted_array):
    """
    Find the missing number in a sorted array of unique integers from 1 to n,
    where one number is missing.

    Args:
        sorted_array (list[int]): A sorted list of unique integers starting from 1.

    Returns:
        int: The missing number.

    Raises:
        ValueError: If the input does not satisfy the problem constraints.
    """
    n = len(sorted_array) + 1
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(sorted_array)

    if actual_sum != expected_sum:
        raise ValueError("The array does not contain a single missing number from 1 to n.")

    return expected_sum - actual_sum

assert find_missing([1,2,3,5],4) == 4
assert find_missing([1,3,4,5],4) == 2
assert find_missing([1,2,3,5,6,7],5) == 4