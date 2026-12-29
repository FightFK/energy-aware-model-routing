def extract_rear_index_elements(strings_tuple):
    """
    Extracts the last character from each string in the given tuple.
    
    Args:
        strings_tuple (tuple): A tuple of strings.
        
    Returns:
        list: A list containing the last character of each string.
    """
    return [s[-1] for s in strings_tuple if len(s) > 0]

# Example usage:
if __name__ == "__main__":
    sample_tuple = ("hello", "world", "python", "code")
    result = extract_rear_index_elements(sample_tuple)
    print(result)  # Output: ['o', 'd', 'n', 'e']

assert extract_rear(('Mers', 'for', 'Vers') ) == ['s', 'r', 's']
assert extract_rear(('Avenge', 'for', 'People') ) == ['e', 'r', 'e']
assert extract_rear(('Gotta', 'get', 'go') ) == ['a', 't', 'o']