def sum_geometric_series(n, first_term, common_ratio):
    """
    Calculate the sum of a geometric progression series up to n terms.
    
    Parameters:
        n (int): Number of terms in the series.
        first_term (float or int): First term of the series.
        common_ratio (float): Common ratio between consecutive terms.
        
    Returns:
        float: Sum of the geometric progression series.
    """
    if n < 1:
        raise ValueError("n must be a positive integer.")
    
    if first_term <= 0 or common_ratio <= 0:
        raise ValueError("first_term and common_ratio must be positive.")
    
    if common_ratio == 1:
        # Geometric series with constant ratio (all terms equal)
        return n * first_term
    
    if common_ratio < 0:
        raise ValueError("common_ratio must be non-negative.")
    
    if common_ratio > 1:
        # For positive integers, the sum is finite and can be computed directly.
        # If common_ratio is negative, the series diverges for positive first_term.
        # We handle this by returning a large number or raising an error based on context.
        # Here we return a large number to indicate divergence.
        return float('inf')
    
    if n == 0:
        return 0
    
    # For common_ratio > 1, the sum is finite and can be computed directly.
    # We use the formula for the sum of a geometric series: S_n = (first_term * (r^n - 1)) / (r - 1)
    # However, we must ensure r != 1 to avoid division by zero.
    
    if common_ratio == 1:
        return n * first_term
    
    denominator = common_ratio - 1
    numerator = first_term * ((common_ratio ** n) - 1)
    
    if denominator == 0:
        raise ValueError("common_ratio must not be equal to 1.")
    
    return numerator / denominator

assert sum_gp(1,5,2)==31
assert sum_gp(1,5,4)==341
assert sum_gp(2,6,3)==728