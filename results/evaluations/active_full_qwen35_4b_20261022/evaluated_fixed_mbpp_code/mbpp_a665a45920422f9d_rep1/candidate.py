def sum_amicable_numbers(limit):
    def get_divisors_sum(n):
        if n <= 1:
            return 0
        divisors = [1]
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                divisors.append(i)
                if i != n // i:
                    divisors.append(n // i)
        return sum(divisors)

    def is_amicable(a, b):
        if a == b:
            return False
        return get_divisors_sum(a) == b and get_divisors_sum(b) == a

    amicable_numbers = set()
    for num in range(1, limit + 1):
        partner = get_divisors_sum(num)
        if partner > num and partner <= limit:
            if is_amicable(num, partner):
                amicable_numbers.add(num)
                amicable_numbers.add(partner)

    return sum(amicable_numbers)

assert amicable_numbers_sum(999)==504
assert amicable_numbers_sum(9999)==31626
assert amicable_numbers_sum(99)==0