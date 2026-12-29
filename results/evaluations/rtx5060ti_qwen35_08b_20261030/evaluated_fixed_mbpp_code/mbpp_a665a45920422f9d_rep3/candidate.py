def sum_amicable_numbers(n):
    """
    Sum all amicable numbers from 1 to n (inclusive).
    
    An amicable pair consists of two distinct numbers that are equal in their 
    "sums of proper divisors". Proper divisors are those excluding the number itself.
    
    Parameters:
        n (int): The upper bound for summing amicable numbers.
    
    Returns:
        int: Sum of all amicable numbers from 1 to n.
    
    Raises:
        ValueError: If n is negative or zero.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    
    # Precompute divisors for efficiency
    def get_divisors(num):
        divs = []
        i = 1
        while i * i <= num:
            if num % i == 0:
                divs.append(i)
                if i * i != num:
                    divs.append(num // i)
            i += 1
        return divs
    
    # Precompute amicable pairs
    amicable_pairs = []
    for i in range(2, int(n**0.5) + 1):
        if get_divisors(i)[0] * get_divisors[i][0] != i:
            continue
        j = get_divisors(i)[1]
        if j > n and (i, j) not in amicable_pairs:
            amicable_pairs.append((i, j))
    
    # Sum all amicable numbers from 1 to n
    total_sum = 0
    for i in range(1, n + 1):
        if i in amicable_pairs:
            total_sum += i
    
    return total_sum

assert amicable_numbers_sum(999)==504
assert amicable_numbers_sum(9999)==31626
assert amicable_numbers_sum(99)==0