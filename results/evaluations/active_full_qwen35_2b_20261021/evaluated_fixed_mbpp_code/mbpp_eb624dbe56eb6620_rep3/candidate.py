def check_sequence(patterns):
    """
    Check if the current index matches any pattern in the patterns array.
    
    Args:
        patterns (list of str): List of strings representing possible next values.
        
    Returns:
        bool: True if the current index is present in patterns, False otherwise.
    """
    return current_index in patterns

assert is_samepatterns(["red","green","green"], ["a", "b", "b"])==True 
assert is_samepatterns(["red","green","greenn"], ["a","b","b"])==False 
assert is_samepatterns(["red","green","greenn"], ["a","b"])==False 