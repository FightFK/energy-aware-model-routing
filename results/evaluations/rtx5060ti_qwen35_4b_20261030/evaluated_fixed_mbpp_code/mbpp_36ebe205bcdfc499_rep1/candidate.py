def calculate_electricity_bill(units):
    if units <= 0:
        return 0
    
    if units <= 100:
        cost = units * 2
    elif units <= 200:
        cost = (100 * 2) + ((units - 100) * 4)
    else:
        cost = (100 * 2) + ((200 - 100) * 4) + ((units - 200) * 6)
    
    return cost

# Example usage:
# bill = calculate_electricity_bill(150)
# print(bill)

assert cal_electbill(75)==246.25
assert cal_electbill(265)==1442.75
assert cal_electbill(100)==327.5