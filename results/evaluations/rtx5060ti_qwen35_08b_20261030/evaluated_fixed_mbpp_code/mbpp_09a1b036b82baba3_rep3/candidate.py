def get_nth_term(n, first_term, last_term, step):
    """
    Find the n-th term in an arithmetic progression.
    
    Parameters:
        n (int): The 1-based index of the term to find.
        first_term (int): The first term of the sequence.
        last_term (int): The last term of the sequence.
        step (int): The common difference between consecutive terms.
    
    Returns:
        int: The n-th term in the arithmetic progression.
    
    Raises:
        ValueError: If n is negative, if no such term exists, or if step is 0.
    """
    # Check for valid inputs
    if n < 1:
        raise ValueError("n must be a positive integer")
    if step == 0:
        raise ValueError("step cannot be zero")
    
    # Calculate the number of terms between first_term and last_term inclusive
    count = (last_term - first_term) // step + 1
    
    # Check if n is within the valid range
    if n < 1 or n > count:
        raise ValueError(f"n ({n}) is out of range for terms from {first_term} to {last_term}")
    
    # Calculate the actual term using the arithmetic progression formula
    return first_term + (n - 1) * step

assert tn_ap(1,5,2)==9
assert tn_ap(2,6,4)==22
assert tn_ap(1,4,5)==16