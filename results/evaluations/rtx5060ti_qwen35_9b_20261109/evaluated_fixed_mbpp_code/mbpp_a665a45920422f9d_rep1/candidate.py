def sum_amicable_numbers(limit):
    def get_divisors_sum(n):
        if n == 1:
            return 0
        total = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i != n // i:
                    total += n // i
        return total

    amicable_set = set()
    for num in range(2, limit + 1):
        sum_div = get_divisors_sum(num)
        if sum_div < limit and sum_div > num:
            sum_div_sum = get_divisors_sum(sum_div)
            if sum_div_sum == num:
                amicable_set.add(num)
                amicable_set.add(sum_div)

    return sum(amicable_set)

assert amicable_numbers_sum(999)==504
assert amicable_numbers_sum(9999)==31626
assert amicable_numbers_sum(99)==0