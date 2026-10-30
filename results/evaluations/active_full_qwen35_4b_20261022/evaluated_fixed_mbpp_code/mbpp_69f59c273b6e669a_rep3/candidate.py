def longest_word_length(text):
    words = text.split()
    if not words:
        return 0
    return max(len(word) for word in words)

assert len_log(["python","PHP","bigdata"]) == 7
assert len_log(["a","ab","abc"]) == 3
assert len_log(["small","big","tall"]) == 5