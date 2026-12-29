def nth_term_geometric_series(a, r, n):
    """
    Calculate the n-th term of a geometric series.
    
    Parameters:
    a (float): The first term of the series.
    r (float): The common ratio of the series.
    n (int): The position of the term to find (1-indexed).
    
    Returns:
    float: The n-th term of the geometric series.
    """
    if n <= 0:
        raise ValueError("n must be a positive integer")
    
    return a * (r ** (n - 1))

assert tn_gp(1,5,2)==16
assert tn_gp(1,5,4)==256
assert tn_gp(2,6,3)==486