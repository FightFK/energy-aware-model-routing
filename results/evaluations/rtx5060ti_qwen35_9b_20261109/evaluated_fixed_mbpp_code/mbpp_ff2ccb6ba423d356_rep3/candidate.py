def get_season(month, day):
    """
    Prints the season based on the given month and day.
    
    Seasons are defined as follows (Northern Hemisphere):
    - Winter: December 21 to March 20
    - Spring: March 21 to June 20
    - Summer: June 21 to September 22
    - Autumn: September 23 to December 20
    
    Args:
        month (int): Month number (1-12)
        day (int): Day of the month (1-31)
    
    Raises:
        ValueError: If month or day is out of valid range
    """
    if not 1 <= month <= 12:
        raise ValueError("Month must be between 1 and 12")
    if not 1 <= day <= 31:
        raise ValueError("Day must be between 1 and 31")
    
    # Convert to tuple for easier comparison
    date = (month, day)
    
    # Define season boundaries as tuples of (month, day)
    winter_start = (12, 21)
    spring_start = (3, 21)
    summer_start = (6, 21)
    autumn_start = (9, 23)
    
    # Check seasons in order
    if date >= winter_start or date < spring_start:
        print("Winter")
    elif date < summer_start:
        print("Spring")
    elif date < autumn_start:
        print("Summer")
    else:
        print("Autumn")

# Example usage (uncomment to test):
# get_season(12, 25)  # Winter
# get_season(3, 20)   # Winter
# get_season(3, 21)   # Spring
# get_season(6, 20)   # Spring
# get_season(6, 21)   # Summer
# get_season(9, 22)   # Summer
# get_season(9, 23)   # Autumn
# get_season(12, 20)  # Autumn

assert month_season('January',4)==('winter')
assert month_season('October',28)==('autumn')
assert month_season('June',6)==('spring')