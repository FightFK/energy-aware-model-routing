def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

assert num_comm_div(2,4) == 2
assert num_comm_div(2,8) == 2
assert num_comm_div(12,24) == 6