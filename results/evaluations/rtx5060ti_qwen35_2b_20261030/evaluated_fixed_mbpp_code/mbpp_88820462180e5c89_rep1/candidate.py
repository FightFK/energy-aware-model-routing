def diff_squared_sum(n):
    """
    Calculate the difference between the squared sum of first n natural numbers
    and the sum of squared first n natural numbers.

    Formula: (sum_{i=1}^n i)^2 - sum_{i=1}^n i^2
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    
    # Sum of squares: n * (n + 1) * (2*n + 1) / 6
    sum_sq = n * (n + 1) * (2 * n + 1) // 6
    
    # Square of the sum: (n * (n + 1)) ** 2
    sq_sum = (n * (n + 1)) ** 2
    
    return sq_sum - sum_sq

assert sum_difference(12)==5434
assert sum_difference(20)==41230
assert sum_difference(54)==2151270