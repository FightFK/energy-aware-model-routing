def has_28_days(month_name):
    """
    Check if the given month name typically has 28 days.
    
    Note: February is the only month that can have exactly 28 days (non-leap year).
    Other months either always have more than 28 days or never have exactly 28.
    This function checks for "February" as the primary candidate for having 28 days.
    
    Args:
        month_name (str): Name of the month (case-insensitive).
        
    Returns:
        bool: True if the month can have 28 days, False otherwise.
    """
    return month_name.lower() == "february"

assert check_monthnum("February")==True
assert check_monthnum("January")==False
assert check_monthnum("March")==False