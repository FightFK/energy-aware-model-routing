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
        ValueError: If n is negative, if no valid range exists, or if step is 0.
    """
    # Validate input types and constraints
    if not isinstance(n, int) or n < 1:
        raise ValueError("n must be a positive integer.")
    
    if not isinstance(first_term, int) or not isinstance(last_term, int):
        raise ValueError("first_term and last_term must be integers.")
    
    if step == 0:
        raise ValueError("step cannot be zero for an arithmetic progression.")
    
    # Check if the range is valid (last_term >= first_term + n * step)
    if last_term < first_term + n * step:
        raise ValueError("The given last_term is less than the expected value for the nth term.")
    
    # Calculate the n-th term using the arithmetic progression formula: a_n = a_1 + (n-1)d
    return first_term + (n - 1) * step

assert tn_ap(1,5,2)==9
assert tn_ap(2,6,4)==22
assert tn_ap(1,4,5)==16