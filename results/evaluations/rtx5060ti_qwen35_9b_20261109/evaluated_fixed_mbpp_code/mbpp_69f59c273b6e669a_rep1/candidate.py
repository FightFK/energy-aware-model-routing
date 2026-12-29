def longest_word_length(words):
    """
    Returns the length of the longest word in a list of words.
    
    Args:
        words (list of str): List of words to evaluate.
        
    Returns:
        int: Length of the longest word, or 0 if the list is empty.
    """
    if not words:
        return 0
    
    return max(len(word) for word in words)

# Example usage:
if __name__ == "__main__":
    sample_words = ["hello", "world", "python", "programming"]
    print(longest_word_length(sample_words))  # Output: 11

assert len_log(["python","PHP","bigdata"]) == 7
assert len_log(["a","ab","abc"]) == 3
assert len_log(["small","big","tall"]) == 5