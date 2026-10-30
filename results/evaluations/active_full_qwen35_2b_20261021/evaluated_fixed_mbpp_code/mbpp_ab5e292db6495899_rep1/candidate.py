def highest_power_of_2_leq(n):
    if n <= 0:
        return 0
    result = 1
    while result * 2 <= n:
        result *= 2
    return result

assert highest_Power_of_2(10) == 8
assert highest_Power_of_2(19) == 16
assert highest_Power_of_2(32) == 32