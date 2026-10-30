def longest_word_length(s):
    if not s:
        return 0
    words = s.split()
    return max(len(word) for word in words)

assert len_log(["python","PHP","bigdata"]) == 7
assert len_log(["a","ab","abc"]) == 3
assert len_log(["small","big","tall"]) == 5