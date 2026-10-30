def get_tn_term(n, r, start):
    """
    Calculate the n-th term of a geometric series starting at 'start' with ratio 'r'.
    
    Parameters:
        n (int): The 1-based index of the term to find.
        r (float): Common ratio of the geometric series.
        start (float): Initial value of the series.
    
    Returns:
        float: The n-th term of the series.
    
    Raises:
        ValueError: If n is negative or if r is not a positive number.
    """
    if n < 1:
        raise ValueError("n must be a positive integer.")
    if r <= 0:
        raise ValueError("r must be a positive number.")
    
    # Handle the case where start is less than r (first term)
    if start < r:
        return start
    
    # Calculate the n-th term using the formula: a_n = a_1 * r^(n-1)
    return start * (r ** (n - 1))

assert tn_gp(1,5,2)==16
assert tn_gp(1,5,4)==256
assert tn_gp(2,6,3)==486