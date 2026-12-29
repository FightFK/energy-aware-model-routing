from collections import Counter

def max_frequency_item(lst):
    """
    Find the item with maximum frequency in a given list.
    
    Parameters:
    lst (list): Input list of items
    
    Returns:
    tuple: (item, count) where item is the element with highest frequency and count is its frequency
    
    Raises:
    ValueError: If input list is empty
    """
    if not lst:
        raise ValueError("Input list cannot be empty")
    
    counts = Counter(lst)
    max_item = None
    max_count = 0
    
    for item, count in counts.items():
        if count > max_count:
            max_count = count
            max_item = item
            
    return max_item, max_count

assert max_occurrences([2,3,8,4,7,9,8,2,6,5,1,6,1,2,3,2,4,6,9,1,2])==(2, 5)
assert max_occurrences([2,3,8,4,7,9,8,7,9,15,14,10,12,13,16,16,18])==(8, 2)
assert max_occurrences([10,20,20,30,40,90,80,50,30,20,50,10])==(20, 3)