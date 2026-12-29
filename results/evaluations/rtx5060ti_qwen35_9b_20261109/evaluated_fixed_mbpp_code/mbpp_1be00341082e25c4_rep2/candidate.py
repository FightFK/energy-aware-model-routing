def nth_smart_number(n):
    """
    Find the n'th smart number.
    
    A smart number is defined as a positive integer that can be expressed 
    in the form of 2^a * 3^b * 5^c where a, b, c are non-negative integers.
    These numbers are also known as 5-smooth numbers or Hamming numbers.
    
    Args:
        n (int): The position of the smart number to find (1-indexed)
        
    Returns:
        int: The n'th smart number
        
    Raises:
        ValueError: If n is less than 1
    """
    if n < 1:
        raise ValueError("n must be a positive integer")
    
    # Use a min-heap to generate smart numbers in order
    import heapq
    
    heap = [1]
    seen = {1}
    count = 0
    result = 0
    
    while count < n:
        current = heapq.heappop(heap)
        result = current
        count += 1
        
        # Generate next possible smart numbers by multiplying with 2, 3, and 5
        for factor in [2, 3, 5]:
            next_num = current * factor
            if next_num not in seen:
                seen.add(next_num)
                heapq.heappush(heap, next_num)
    
    return result

assert smartNumber(1) == 30
assert smartNumber(50) == 273
assert smartNumber(1000) == 2664