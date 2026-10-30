def calculate_electricity_bill(kwh, rate_per_kwh):
    """
    Calculate the electricity bill based on consumption and rate.

    Parameters:
    kwh (float): Electricity consumption in kilowatt-hours.
    rate_per_kwh (float): Cost per kilowatt-hour.

    Returns:
    float: Total electricity bill amount.
    """
    return kwh * rate_per_kwh

assert cal_electbill(75)==246.25
assert cal_electbill(265)==1442.75
assert cal_electbill(100)==327.5