def count_char_frequency(s):
    """
    Counts the frequency of each character in the given string.

    Args:
        s (str): The input string.

    Returns:
        dict: A dictionary with characters as keys and their frequencies as values.
    """
    frequency = {}
    for char in s:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1
    return frequency

# Example usage:
if __name__ == "__main__":
    sample_string = "hello world"
    result = count_char_frequency(sample_string)
    print(result)

assert char_frequency('python')=={'p': 1, 'y': 1, 't': 1, 'h': 1, 'o': 1, 'n': 1}
assert char_frequency('program')=={'p': 1, 'r': 2, 'o': 1, 'g': 1, 'a': 1, 'm': 1}
assert char_frequency('language')=={'l': 1, 'a': 2, 'n': 1, 'g': 2, 'u': 1, 'e': 1}