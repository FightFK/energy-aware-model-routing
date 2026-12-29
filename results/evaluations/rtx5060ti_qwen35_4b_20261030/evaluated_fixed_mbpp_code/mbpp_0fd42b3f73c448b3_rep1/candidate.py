def count_odd_rotations(s: str) -> int:
    """
    Counts how many rotations of a binary string have an odd integer value.
    
    Args:
        s (str): A binary string consisting of '0's and '1's.
        
    Returns:
        int: The count of rotations that result in an odd number.
    """
    if not s:
        return 0
    
    n = len(s)
    count = 0
    
    # Check the original string (rotation 0)
    if int(s, 2) % 2 == 1:
        count += 1
    
    # Generate and check all other rotations
    for i in range(1, n):
        rotated = s[i:] + s[:i]
        if int(rotated, 2) % 2 == 1:
            count += 1
            
    return count

assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2