def remove_digits_from_strings(string_list):
    """
    Removes all digits from each string in the input list and returns the cleaned list.
    
    Args:
        string_list (list of str): List of strings to process.
        
    Returns:
        list of str: List with digits removed from each string.
    """
    return ["".join(char for char in s if not char.isdigit()) for s in string_list]

assert remove(['4words', '3letters', '4digits']) == ['words', 'letters', 'digits']
assert remove(['28Jan','12Jan','11Jan']) == ['Jan','Jan','Jan']
assert remove(['wonder1','wonder2','wonder3']) == ['wonder','wonder','wonder']