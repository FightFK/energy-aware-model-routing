def nth_term(a, d, n):
    """
    Find the t-nth term of an arithmetic progression.
    
    Parameters:
    a (int or float): First term of the AP
    d (int or float): Common difference
    n (int): Position in the sequence (1-based index)
    
    Returns:
    int or float: The nth term
    
    Raises:
    ValueError: If n is not a positive integer
    TypeError: If inputs are not integers or if n is not an integer
    """
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n <= 0:
        raise ValueError("n must be a positive integer")
    
    return a + (n - 1) * d

assert tn_ap(1,5,2)==9
assert tn_ap(2,6,4)==22
assert tn_ap(1,4,5)==16