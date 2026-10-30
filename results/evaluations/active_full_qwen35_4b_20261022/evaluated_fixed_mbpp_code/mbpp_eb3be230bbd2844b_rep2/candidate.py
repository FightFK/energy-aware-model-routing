def has_letter_and_number(s):
    return any(c.isalpha() for c in s) and any(c.isdigit() for c in s)

assert check_String('thishasboth29') == True
assert check_String('python') == False
assert check_String ('string') == False