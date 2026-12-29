def sum_geometric_progression(a, r, n):
    """
    Calculate the sum of a geometric progression series.
    
    Parameters:
    a (float): First term of the series
    r (float): Common ratio of the series
    n (int): Number of terms in the series
    
    Returns:
    float: Sum of the geometric progression series
    
    Raises:
    ValueError: If n is not a positive integer
    """
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Number of terms (n) must be a positive integer")
    
    if r == 1:
        return a * n
    
    return a * (1 - r ** n) / (1 - r)

assert sum_gp(1,5,2)==31
assert sum_gp(1,5,4)==341
assert sum_gp(2,6,3)==728