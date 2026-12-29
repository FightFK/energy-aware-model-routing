def has_31_days(month):
    """
    Check if the given month number contains 31 days.
    
    Args:
        month (int): Month number (1-12)
        
    Returns:
        bool: True if the month has 31 days, False otherwise
    """
    if not isinstance(month, int) or month < 1 or month > 12:
        raise ValueError("Month must be an integer between 1 and 12")
    
    months_with_31_days = [1, 3, 5, 7, 8, 10, 12]
    return month in months_with_31_days

assert check_monthnumb_number(5)==True
assert check_monthnumb_number(2)==False
assert check_monthnumb_number(6)==False