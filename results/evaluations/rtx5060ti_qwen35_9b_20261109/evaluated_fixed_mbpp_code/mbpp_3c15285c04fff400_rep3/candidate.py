def count_digits_and_letters(s):
    """
    Calculate the number of digits and letters in a string.
    
    Parameters:
    s (str): The input string
    
    Returns:
    tuple: A tuple containing (count_of_digits, count_of_letters)
    """
    digit_count = 0
    letter_count = 0
    
    for char in s:
        if char.isdigit():
            digit_count += 1
        elif char.isalpha():
            letter_count += 1
            
    return digit_count, letter_count

# Example usage:
if __name__ == "__main__":
    test_string = "Hello World! 123"
    digits, letters = count_digits_and_letters(test_string)
    print(f"Digits: {digits}, Letters: {letters}")

assert dig_let("python")==(6,0)
assert dig_let("program")==(7,0)
assert dig_let("python3.0")==(6,2)