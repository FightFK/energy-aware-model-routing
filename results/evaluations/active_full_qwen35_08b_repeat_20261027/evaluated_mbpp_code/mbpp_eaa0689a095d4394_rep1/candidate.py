def is_month_with_28_days(month_name):
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    for month in months:
        if month == month_name:
            return True
    return False

# Example usage:
if __name__ == "__main__":
    print(is_month_with_28_days("January"))  # True
    print(is_month_with_28_days("February"))  # False
    print(is_month_with_28_days("December"))  # True

assert check_monthnum("February")==True
assert check_monthnum("January")==False
assert check_monthnum("March")==False