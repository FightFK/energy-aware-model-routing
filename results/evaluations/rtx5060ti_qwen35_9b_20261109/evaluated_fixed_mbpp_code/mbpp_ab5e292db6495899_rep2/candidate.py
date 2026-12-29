def highest_power_of_2(n):
    if n <= 0:
        return 0
    power = 1
    while power * 2 <= n:
        power *= 2
    return power

assert highest_Power_of_2(10) == 8
assert highest_Power_of_2(19) == 16
assert highest_Power_of_2(32) == 32