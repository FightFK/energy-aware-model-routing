def has_28_days(month_name):
    """
    Check if the given month name contains 28 days.
    
    Args:
        month_name (str): Name of a month (e.g., "January", "February")
    
    Returns:
        bool: True if the month has 28 days, False otherwise.
    """
    months_with_28_days = {
        'January', 'March', 'May', 'July', 'August', 'October', 'December'
    }
    return month_name.lower() in months_with_28_days

assert check_monthnum("February")==True
assert check_monthnum("January")==False
assert check_monthnum("March")==False