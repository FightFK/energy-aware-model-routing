def calculate_electricity_bill(meters, rate_per_meter):
    """
    Calculate the total electricity bill based on usage and rate per meter.
    
    Parameters:
    meters (float): Number of meters used for electricity.
    rate_per_meter (float): Rate charged per meter of electricity.
    
    Returns:
    float: Total electricity bill in dollars.
    
    Raises:
    ValueError: If either parameter is not a number or is negative.
    """
    if not isinstance(meters, (int, float)) or meters <= 0:
        raise ValueError("meters must be a positive number.")
    if not isinstance(rate_per_meter, (int, float)) or rate_per_meter <= 0:
        raise ValueError("rate_per_meter must be a positive number.")
    
    return meters * rate_per_meter

assert cal_electbill(75)==246.25
assert cal_electbill(265)==1442.75
assert cal_electbill(100)==327.5