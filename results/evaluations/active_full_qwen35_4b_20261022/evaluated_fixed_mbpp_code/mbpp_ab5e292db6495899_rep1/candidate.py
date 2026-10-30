def highest_power_of_2(n):
    if n <= 0:
        return 0
    
    # Find the most significant bit position
    msb = n.bit_length() - 1
    
    # Calculate 2^msb
    return 1 << msb

assert highest_Power_of_2(10) == 8
assert highest_Power_of_2(19) == 16
assert highest_Power_of_2(32) == 32