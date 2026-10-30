def count_rotations_with_odd_value(s):
    """
    Count the number of rotations of a binary string that result in an odd value.
    
    Args:
        s (str): A binary string consisting of '0' and '1'.
        
    Returns:
        int: The count of such rotations.
    """
    n = len(s)
    if n == 0:
        return 0
    
    # Count the number of '1's in the original string
    ones_count = s.count('1')
    
    # A rotation is valid if it has an odd number of '1's
    # Since we're counting rotations, each unique rotation corresponds to a unique
    # starting position. The total number of rotations is n.
    # We need to find how many of these n rotations have an odd count of '1's.
    
    # Count how many rotations have an even number of '1's
    even_count = 0
    
    for i in range(n):
        current_ones = s[i:i+n]
        if current_ones.count('1') % 2 == 0:
            even_count += 1
            
    return n - even_count

# Example usage:
if __name__ == "__main__":
    # Test cases
    test_cases = [
        "110",
        "011",
        "101",
        "100",
        "001",
        "111",
        "1101",
        "1011"
    ]
    
    for s in test_cases:
        result = count_rotations_with_odd_value(s)
        print(f"{s} -> {result}")

assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2