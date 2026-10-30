def nth_term_geometric(a, r, n):
    """
    Calculate the n-th term of a geometric series.
    
    Parameters:
        a (float): The first term of the geometric series.
        r (float): The common ratio.
        n (int): The position of the term to find (1-based index).
        
    Returns:
        float: The n-th term of the geometric series.
    """
    return a * (r ** (n - 1))

assert tn_gp(1,5,2)==16
assert tn_gp(1,5,4)==256
assert tn_gp(2,6,3)==486