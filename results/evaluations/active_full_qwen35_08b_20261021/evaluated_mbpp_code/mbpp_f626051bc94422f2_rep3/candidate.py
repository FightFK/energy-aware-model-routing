def is_month_with_31_days(month):
    """
    Check if a given month number contains 31 days.
    
    Parameters:
        month (int): The month number (1-12).
    
    Returns:
        bool: True if the month has 31 days, False otherwise.
    """
    # Valid months with 31 days in a Gregorian calendar
    valid_months = [1, 3, 5, 7, 8, 10, 12]
    
    return month in valid_months

assert check_monthnumb_number(5)==True
assert check_monthnumb_number(2)==False
assert check_monthnumb_number(6)==False