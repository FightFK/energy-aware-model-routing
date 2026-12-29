def count_digits_and_letters(s):
    digit_count = sum(1 for char in s if char.isdigit())
    letter_count = sum(1 for char in s if char.isalpha())
    return digit_count, letter_count

assert dig_let("python")==(6,0)
assert dig_let("program")==(7,0)
assert dig_let("python3.0")==(6,2)