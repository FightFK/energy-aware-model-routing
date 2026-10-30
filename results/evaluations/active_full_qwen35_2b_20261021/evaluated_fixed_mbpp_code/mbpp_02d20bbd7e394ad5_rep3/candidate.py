def nth_term(a, r, n):
    """
    Calculate the nth term of a geometric series.

    Parameters:
        a (float or int): First term of the series
        r (float or int): Common ratio
        n (int): Position of the term to find (1-based index)

    Returns:
        float: The nth term of the series

    Raises:
        ValueError: If n is not a positive integer
    """
    if not isinstance(n, int) or n <= 0:
        raise ValueError("n must be a positive integer")
    
    return a * (r ** (n - 1))

assert tn_gp(1,5,2)==16
assert tn_gp(1,5,4)==256
assert tn_gp(2,6,3)==486