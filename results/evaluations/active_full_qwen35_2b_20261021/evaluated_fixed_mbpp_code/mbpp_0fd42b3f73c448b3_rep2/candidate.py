def count_rotations_with_odd_value(s: str) -> int:
    """
    Count the number of rotations of a binary string that have an odd value.
    
    A rotation is obtained by shifting the string to the left cyclically.
    The value of a binary string is the integer represented by its bits.
    An odd value means the least significant bit (the last character) is '1'.
    
    Args:
        s (str): A binary string consisting of '0' and '1'.
        
    Returns:
        int: The count of rotations with an odd value.
    """
    n = len(s)
    if n == 0:
        return 0
    
    # Count how many rotations result in a string ending with '1'
    # This is equivalent to counting the number of '1's in the original string
    count = s.count('1')
    
    return count

assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2