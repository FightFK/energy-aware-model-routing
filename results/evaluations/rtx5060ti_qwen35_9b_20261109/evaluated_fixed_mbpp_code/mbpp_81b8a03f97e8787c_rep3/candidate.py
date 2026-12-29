def find_smallest_number(numbers):
    if not numbers:
        raise ValueError("The list cannot be empty.")
    
    return min(numbers)

assert smallest_num([10, 20, 1, 45, 99]) == 1
assert smallest_num([1, 2, 3]) == 1
assert smallest_num([45, 46, 50, 60]) == 45