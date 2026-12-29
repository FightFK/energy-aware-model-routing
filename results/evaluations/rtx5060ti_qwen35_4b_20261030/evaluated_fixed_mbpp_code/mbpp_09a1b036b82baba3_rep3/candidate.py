def nth_term_arithmetic_progression(a, d, n):
    """
    Calculate the n-th term of an arithmetic progression.
    
    Parameters:
        a (int or float): The first term of the progression.
        d (int or float): The common difference between terms.
        n (int): The position of the term to find (1-based index).
        
    Returns:
        int or float: The n-th term of the arithmetic progression.
    """
    return a + (n - 1) * d

assert tn_ap(1,5,2)==9
assert tn_ap(2,6,4)==22
assert tn_ap(1,4,5)==16