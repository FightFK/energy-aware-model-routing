import re

def find_five_char_words(text):
    """
    Finds all words that are exactly five characters long in the given string using regex.
    
    Parameters:
        text (str): The input string to search in.
        
    Returns:
        list: A list of all 5-character words found.
    """
    pattern = r'\b\w{5}\b'
    return re.findall(pattern, text)

assert find_long_word('Please move back to strem') == ['strem']
assert find_long_word('4K Ultra HD streaming player') == ['Ultra']
assert find_long_word('Streaming Media Player') == ['Media']