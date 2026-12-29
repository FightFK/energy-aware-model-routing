def is_undulating(n):
    """
    Check if a number is undulating (i.e., it has an odd number of digits).
    
    Parameters:
        n (int): The number to check.
    
    Returns:
        bool: True if the number is undulating, False otherwise.
    """
    # Convert to string and count digits
    s = str(n)
    digit_count = len(s)

    # Undulating numbers are those with an odd number of digits
    return digit_count % 2 == 1

assert is_undulating("1212121") == True
assert is_undulating("1991") == False
assert is_undulating("121") == True