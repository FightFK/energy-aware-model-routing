def count_chars(s):
    """
    Calculate the total number of digits and letters in a string.
    
    Parameters:
        s (str): The input string to analyze.
        
    Returns:
        int: The sum of digit counts and letter counts.
    """
    digit_count = 0
    letter_count = 0
    
    for char in s:
        if char.isdigit():
            digit_count += 1
        elif char.isalpha():
            letter_count += 1
            
    return digit_count + letter_count

assert dig_let("python")==(6,0)
assert dig_let("program")==(7,0)
assert dig_let("python3.0")==(6,2)