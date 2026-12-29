def find_parity(n):
    """
    Returns the parity of a given integer n.
    Parity is 0 if even, 1 if odd.
    
    Args:
        n (int): The input number.
        
    Returns:
        int: 0 for even, 1 for odd.
    """
    return n % 2

assert find_Parity(12) == "Even Parity"
assert find_Parity(7) == "Odd Parity"
assert find_Parity(10) == "Even Parity"