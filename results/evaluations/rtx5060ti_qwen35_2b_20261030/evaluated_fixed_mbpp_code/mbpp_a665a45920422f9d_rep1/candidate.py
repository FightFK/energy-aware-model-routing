def sum_amicable_numbers(n):
    """
    Sum all amicable numbers from 1 to n (inclusive).

    An amicable pair consists of two distinct positive integers a and b such that:
      - The sum of the proper divisors of a equals b.
      - The sum of the proper divisors of b equals a.

    This function returns the sum of all amicable numbers <= n.
    """
    def proper_divisor_sum(num):
        if num < 2:
            return 0
        total = 1  # count itself
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                total += i
                if i != num // i:
                    total += num // i
        return total

    def is_amicable(n):
        return proper_divisor_sum(n) == n and proper_divisor_sum(n) != n

    amicable_list = []
    for a in range(1, n + 1):
        if is_amicable(a):
            b = proper_divisor_sum(a)
            if b <= n:
                amicable_list.append(a)
                if a != b:
                    amicable_list.append(b)

    return sum(amicable_list)


# Example usage:
# print(sum_amicable_numbers(100))  # Output will be the sum of all amicable numbers <= 100

assert amicable_numbers_sum(999)==504
assert amicable_numbers_sum(9999)==31626
assert amicable_numbers_sum(99)==0