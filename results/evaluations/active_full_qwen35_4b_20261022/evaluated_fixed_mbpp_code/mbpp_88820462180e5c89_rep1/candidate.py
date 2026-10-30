def calculate_difference(n):
    """
    Calculates the difference between the squared sum of the first n natural numbers
    and the sum of squared first n natural numbers.
    
    Formula: (sum(1..n))^2 - sum(i^2 for i in 1..n)
    """
    # Sum of first n natural numbers: n * (n + 1) / 2
    sum_n = n * (n + 1) // 2
    
    # Square of the sum
    squared_sum = sum_n ** 2
    
    # Sum of squares of first n natural numbers: n * (n + 1) * (2n + 1) / 6
    sum_squares = n * (n + 1) * (2 * n + 1) // 6
    
    return squared_sum - sum_squares

assert sum_difference(12)==5434
assert sum_difference(20)==41230
assert sum_difference(54)==2151270