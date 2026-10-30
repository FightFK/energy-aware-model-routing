def remove_char(s, char):
    return ''.join(c for c in s if c != char)

assert remove_Char("aba",'a') == "b"
assert remove_Char("toggle",'g') == "tole"
assert remove_Char("aabbc",'b') == "aac"