def reverse_strings_in_list(lst):
    """
    Reverse each string in the input list and return a new list with reversed strings.
    
    Parameters:
        lst (list[str]): List of string values to be processed.
        
    Returns:
        list[str]: A new list where each string is reversed.
    """
    result = []
    for item in lst:
        if isinstance(item, str):
            result.append(item[::-1])
        else:
            raise TypeError("Input must contain only strings.")
    return result

assert reverse_string_list(['Red', 'Green', 'Blue', 'White', 'Black'])==['deR', 'neerG', 'eulB', 'etihW', 'kcalB']
assert reverse_string_list(['john','amal','joel','george'])==['nhoj','lama','leoj','egroeg']
assert reverse_string_list(['jack','john','mary'])==['kcaj','nhoj','yram']