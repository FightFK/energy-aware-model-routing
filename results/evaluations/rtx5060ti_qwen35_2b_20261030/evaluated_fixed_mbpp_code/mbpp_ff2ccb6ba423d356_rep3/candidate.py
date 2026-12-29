def get_season(month, day):
    """
    Print the season for the given month and day.

    Parameters:
        month (int): Month number (1-12)
        day (int): Day of the month (1-31)

    Returns:
        None
    """
    if 1 <= month <= 12:
        if 1 <= day <= 31:
            if month in [1, 2, 3]:
                print("Winter")
            elif month in [4, 5, 6]:
                print("Spring")
            elif month in [7, 8, 9]:
                print("Summer")
            else:
                print("Fall")
        else:
            print("Invalid day")
    else:
        print("Invalid month")

assert month_season('January',4)==('winter')
assert month_season('October',28)==('autumn')
assert month_season('June',6)==('spring')