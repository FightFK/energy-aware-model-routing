def nth_smart_number(n):
    """
    Finds the n'th smart number.
    
    A smart number is defined as a positive integer that contains 
    only digits 1, 2, and 3. The sequence starts: 1, 2, 3, 11, 12, 13, 21, ...
    
    This function uses a recursive approach with memoization to generate smart numbers.
    """
    from functools import lru_cache
    
    @lru_cache(maxsize=None)
    def generate_smart_numbers():
        if n == 0:
            return []
        
        # Base case: single digit smart numbers
        base = [1, 2, 3]
        
        # Recursive step: append digits to existing smart numbers
        result = []
        for num in base:
            for i in range(1, n + 1):
                if len(result) >= n:
                    break
                new_num = int(str(num) + str(i))
                result.append(new_num)
        
        return result[:n]

    # Generate the first n smart numbers and return the nth one (0-indexed logic adjusted)
    # Actually, let's use a more direct approach:
    # We can generate them by treating them as base-3 numbers but mapping digits 1,2,3 instead of 0,1,2
    
    def to_smart_number(n):
        if n == 0:
            return 1
        
        result = []
        while n > 0:
            remainder = (n - 1) % 3 + 1  # Map 0->1, 1->2, 2->3
            result.append(str(remainder))
            n = (n - 1) // 3
        
        return int("".join(reversed(result)))
    
    return to_smart_number(n)

assert smartNumber(1) == 30
assert smartNumber(50) == 273
assert smartNumber(1000) == 2664