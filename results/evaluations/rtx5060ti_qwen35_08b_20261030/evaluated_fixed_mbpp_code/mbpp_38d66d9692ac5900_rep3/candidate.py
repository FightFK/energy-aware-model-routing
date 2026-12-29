from collections import Counter

def max_frequency_in_list(lst):
    """
    Find the item with the maximum frequency in a given list.
    
    Parameters:
    lst (list): A list of items to analyze
    
    Returns:
    tuple: (item, count) where 'item' is the element with maximum frequency and 'count' is its frequency.
             If multiple elements have the same maximum frequency, returns any one of them.
    
    Raises:
    ValueError: If the list is empty or contains non-iterable elements.
    """
    if not lst:
        raise ValueError("List cannot be empty.")
    
    # Check for non-iterable elements
    for item in lst:
        if not isinstance(item, (int, float)):
            raise TypeError(f"List must contain only iterables of type int or float.")
    
    # Count frequencies
    counter = Counter(lst)
    
    # Find the maximum frequency
    max_freq = max(counter.values())
    candidates = [item for item, count in counter.items() if count == max_freq]
    
    return max(candidates) if candidates else None

assert max_occurrences([2,3,8,4,7,9,8,2,6,5,1,6,1,2,3,2,4,6,9,1,2])==(2, 5)
assert max_occurrences([2,3,8,4,7,9,8,7,9,15,14,10,12,13,16,16,18])==(8, 2)
assert max_occurrences([10,20,20,30,40,90,80,50,30,20,50,10])==(20, 3)