def has_28_days(month_name: str) -> bool:
    """
    Check if the given month name contains 28 days.
    
    All months have at least 28 days, so this returns True for all valid month names.
    Returns False for invalid month names.
    """
    valid_months = [
        "january", "february", "march", "april", "may", "june",
        "july", "august", "september", "october", "november", "december"
    ]
    
    if month_name.lower() in valid_months:
        return True
    else:
        return False

assert check_monthnum("February")==True
assert check_monthnum("January")==False
assert check_monthnum("March")==False