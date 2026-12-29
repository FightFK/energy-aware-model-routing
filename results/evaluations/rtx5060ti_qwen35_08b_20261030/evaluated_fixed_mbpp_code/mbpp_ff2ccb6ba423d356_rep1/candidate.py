def get_season(month, day):
    """
    Determine the season based on the month and day of the year.
    
    Parameters:
        month (int): The month number (1-12)
        day (int): The day of the month (1-31)
    
    Returns:
        str: The season name ('Spring', 'Summer', 'Autumn', or 'Winter')
    
    Raises:
        ValueError: If month is not between 1 and 12, or day is not between 1 and 31.
    """
    if not (1 <= month <= 12):
        raise ValueError("Month must be between 1 and 12")
    
    if not (1 <= day <= 31):
        raise ValueError("Day must be between 1 and 31")
    
    # Determine the season based on the month
    if month == 3 or month == 4:
        return 'Spring'
    elif month == 5 or month == 6:
        return 'Summer'
    elif month == 7 or month == 8:
        return 'Autumn'
    else:
        return 'Winter'

assert month_season('January',4)==('winter')
assert month_season('October',28)==('autumn')
assert month_season('June',6)==('spring')