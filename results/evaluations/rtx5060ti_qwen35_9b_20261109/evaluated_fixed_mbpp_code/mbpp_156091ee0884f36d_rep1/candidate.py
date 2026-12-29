import re

def find_five_char_words(text):
    pattern = r'\b\w{5}\b'
    return re.findall(pattern, text)

assert find_long_word('Please move back to strem') == ['strem']
assert find_long_word('4K Ultra HD streaming player') == ['Ultra']
assert find_long_word('Streaming Media Player') == ['Media']