def get_parity(n):
    """
    Returns the parity of a given integer n.
    Parity is 0 if the number has an even number of set bits (even parity),
    and 1 if it has an odd number of set bits (odd parity).
    
    Args:
        n (int): The input integer.
        
    Returns:
        int: 0 for even parity, 1 for odd parity.
    """
    # Convert to absolute value to handle negative numbers correctly in binary representation
    n = abs(n)
    
    # Count the number of set bits (1s) in the binary representation
    count = bin(n).count('1')
    
    # Return 0 if even, 1 if odd
    return count % 2

assert find_Parity(12) == "Even Parity"
assert find_Parity(7) == "Odd Parity"
assert find_Parity(10) == "Even Parity"