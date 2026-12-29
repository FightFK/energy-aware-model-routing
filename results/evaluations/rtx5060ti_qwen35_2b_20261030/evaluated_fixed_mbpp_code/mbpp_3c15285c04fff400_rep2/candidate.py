def count_chars(s):
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    
    digit_count = sum(1 for c in s if c.isdigit())
    letter_count = sum(1 for c in s if c.isalpha())
    
    return digit_count, letter_count

assert dig_let("python")==(6,0)
assert dig_let("program")==(7,0)
assert dig_let("python3.0")==(6,2)