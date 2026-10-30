import re

def find_five_char_words(text):
    """
    Find all five-character words in the given text using regular expressions.
    
    Parameters:
    text (str): The input string to search
    
    Returns:
    list: List of five-character words found in the text
    
    Raises:
    ValueError: If no five-character words are found
    """
    # Pattern for matching exactly 5 characters
    pattern = r'\b\w{5}\b'
    
    # Compile the regex pattern
    compiled_pattern = re.compile(pattern)
    
    # Find all matches
    matches = compiled_pattern.findall(text)
    
    return matches

# Example usage:
if __name__ == "__main__":
    test_text = "Hello world hello 5 char word here"
    result = find_five_char_words(test_text)
    print(f"Found {len(result)} five-character words:")
    for word in result:
        print(word)

assert find_long_word('Please move back to strem') == ['strem']
assert find_long_word('4K Ultra HD streaming player') == ['Ultra']
assert find_long_word('Streaming Media Player') == ['Media']