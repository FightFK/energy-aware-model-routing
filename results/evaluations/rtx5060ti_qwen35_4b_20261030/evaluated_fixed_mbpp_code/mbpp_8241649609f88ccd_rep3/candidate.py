def is_undulating(n):
    """
    Check if a number is undulating (alternating strictly between increasing and decreasing digits).
    
    An undulating number has no two adjacent digits equal, and the sequence of differences 
    between consecutive digits alternates in sign.
    
    Examples:
        12345 -> False (all increasing)
        12321 -> True (up-down-up-down)
        12231 -> False (two adjacent equal digits)
        1234 -> False (only one direction change possible, not alternating)
    """
    s = str(n)
    if len(s) < 2:
        return True  # Single digit is trivially undulating
    
    prev_diff = None
    for i in range(1, len(s)):
        diff = int(s[i]) - int(s[i-1])
        
        # Check for equal adjacent digits
        if diff == 0:
            return False
        
        # Check for alternating direction
        if prev_diff is not None and (diff > 0) == (prev_diff > 0):
            return False
        
        prev_diff = diff
    
    return True

assert is_undulating("1212121") == True
assert is_undulating("1991") == False
assert is_undulating("121") == True