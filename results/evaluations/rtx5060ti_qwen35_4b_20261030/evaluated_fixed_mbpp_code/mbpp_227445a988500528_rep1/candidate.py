def sum_geometric_progression(first_term, ratio, num_terms):
    """
    Calculate the sum of a geometric progression series.
    
    Parameters:
        first_term (float): The first term of the series.
        ratio (float): The common ratio between terms.
        num_terms (int): The number of terms to sum.
        
    Returns:
        float: The sum of the geometric progression.
    """
    if num_terms == 0:
        return 0
    
    if abs(ratio - 1) < 1e-9:
        # Special case when ratio is approximately 1
        return first_term * num_terms
    
    # Formula for sum of GP: S_n = a * (r^n - 1) / (r - 1)
    return first_term * ((ratio ** num_terms - 1) / (ratio - 1))

assert sum_gp(1,5,2)==31
assert sum_gp(1,5,4)==341
assert sum_gp(2,6,3)==728