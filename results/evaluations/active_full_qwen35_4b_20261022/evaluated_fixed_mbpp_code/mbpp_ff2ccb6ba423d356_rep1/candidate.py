def get_season(month, day):
    """
    Returns the season name based on the given month and day.
    
    Parameters:
        month (int): Month of the year (1-12)
        day (int): Day of the month
    
    Returns:
        str: Season name ('Spring', 'Summer', 'Fall', or 'Winter')
    """
    if 3 <= month <= 5:
        return "Spring"
    elif 6 <= month <= 8:
        return "Summer"
    elif 9 <= month <= 11:
        return "Fall"
    else:
        return "Winter"

# Example usage:
# print(get_season(7, 15))  # Output: Summer

assert month_season('January',4)==('winter')
assert month_season('October',28)==('autumn')
assert month_season('June',6)==('spring')