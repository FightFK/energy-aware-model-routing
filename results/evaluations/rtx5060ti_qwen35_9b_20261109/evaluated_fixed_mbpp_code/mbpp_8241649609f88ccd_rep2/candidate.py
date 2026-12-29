def is_undulating(n):
    """
    Check if a number is undulating.
    An undulating number is a positive integer with an alternating pattern of digits,
    such as 121, 12321, 12121, etc. The pattern must be strictly alternating (e.g., ABAB...).
    
    Args:
        n (int): The number to check.
        
    Returns:
        bool: True if the number is undulating, False otherwise.
    """
    # Convert number to string for digit analysis
    s = str(n)
    
    # Single-digit numbers are not considered undulating in standard definitions
    if len(s) < 3:
        return False
    
    # Check for repeating single digit (e.g., 111, 222) - these are repdigits, not undulating
    if s[0] == s[-1]:
        # For odd length, check middle; for even length, check pattern consistency
        pass
    
    # Extract first two digits to determine the pattern
    d1 = int(s[0])
    d2 = int(s[1])
    
    # If first two digits are same, it can't be undulating (needs alternation)
    if d1 == d2:
        return False
    
    # Determine expected pattern based on length parity
    # Pattern ABAB... for even length, ABCABC... is not allowed, must be strictly 2-digit repeat
    # Actually, standard definition: digits alternate between two values (A and B)
    # e.g., 1212, 12321 (wait, 12321 has 3 distinct digits in sequence? No, 1-2-3-2-1 is palindromic but not undulating)
    # True undulating: 121, 12321 is NOT undulating by strict definition. 
    # Strict undulating: only two alternating digits, e.g., 12121 (A=1, B=2), 12321 is not valid because 1->2->3 breaks the 2-digit cycle.
    
    # Let's implement strict 2-digit alternation check
    pattern = [d1, d2]
    
    for i in range(2

assert is_undulating("1212121") == True
assert is_undulating("1991") == False
assert is_undulating("121") == True