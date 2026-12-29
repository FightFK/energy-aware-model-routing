import re

def find_five_char_words(text):
    pattern = r'\b[a-zA-Z]{5}\b'
    return re.findall(pattern, text)

# Example usage:
if __name__ == "__main__":
    sample_text = "The quick brown fox jumps over the lazy dog. The five letter word is found here."
    words = find_five_char_words(sample_text)
    print(words)

assert find_long_word('Please move back to strem') == ['strem']
assert find_long_word('4K Ultra HD streaming player') == ['Ultra']
assert find_long_word('Streaming Media Player') == ['Media']