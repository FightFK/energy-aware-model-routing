def is_undulating(n):
    """
    Check if a number is undulating (i.e., it has at least one pair of adjacent digits with different parity).
    
    A number is undulating if there exist two adjacent digits d_i and d_{i+1} such that 
    (d_i + d_{i+1}) % 2 != 0. This means the sum of the two digits is odd.
    
    Parameters:
        n (int): The number to check
        
    Returns:
        bool: True if the number is undulating, False otherwise
    """
    s = str(n)
    for i in range(len(s) - 1):
        d1 = int(s[i])
        d2 = int(s[i+1])
        if (d1 + d2) % 2 != 0:
            return True
    return False

# Example usage:
# print(is_undulating(123))   # Output: True (1+2=3 is odd)
# print(is_undulating(111))   # Output: False (1+1=2 is even for all pairs)

assert is_undulating("1212121") == True
assert is_undulating("1991") == False
assert is_undulating("121") == True