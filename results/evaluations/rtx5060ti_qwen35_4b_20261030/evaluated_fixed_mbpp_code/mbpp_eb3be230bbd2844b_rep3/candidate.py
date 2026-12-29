def has_letter_and_number(s):
    has_letter = any(c.isalpha() for c in s)
    has_number = any(c.isdigit() for c in s)
    return has_letter and has_number

assert check_String('thishasboth29') == True
assert check_String('python') == False
assert check_String ('string') == False