def count_odd_rotations(s: str) -> int:
    """
    Counts the number of rotations of a binary string that result in an odd integer value.
    
    A binary number is odd if and only if its least significant bit (the last character) is '1'.
    Therefore, we simply count how many times '1' appears in the string.
    
    Args:
        s (str): A binary string consisting of '0's and '1's.
        
    Returns:
        int: The count of rotations with an odd value.
    """
    if not s:
        return 0
    
    # The number of odd rotations is exactly the count of '1's in the string.
    return s.count('1')

# Example usage:
if __name__ == "__main__":
    test_cases = ["101", "000", "111", "10010"]
    for t in test_cases:
        print(f"String: {t}, Count of odd rotations: {count_odd_rotations(t)}")

assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2