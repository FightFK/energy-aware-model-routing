def calculate_electricity_bill(units_consumed, tariff_per_unit=0.12, tax_rate=0.15):
    """
    Calculate the total electricity bill based on units consumed.
    
    Parameters:
    - units_consumed (float): Number of electricity units consumed.
    - tariff_per_unit (float): Cost per unit of electricity.
    - tax_rate (float): Tax rate as a decimal (e.g., 0.15 for 15%).
    
    Returns:
    - float: Total bill amount including tax.
    """
    subtotal = units_consumed * tariff_per_unit
    tax_amount = subtotal * tax_rate
    total_bill = subtotal + tax_amount
    return round(total_bill, 2)

assert cal_electbill(75)==246.25
assert cal_electbill(265)==1442.75
assert cal_electbill(100)==327.5