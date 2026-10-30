def reverse_strings_in_list(strings):
    """
    Reverses each string in the given list and returns the new list.

    Parameters:
        strings (list[str]): List of string values to be reversed.

    Returns:
        list[str]: New list with each string reversed.
    """
    return [s[::-1] for s in strings]

assert reverse_string_list(['Red', 'Green', 'Blue', 'White', 'Black'])==['deR', 'neerG', 'eulB', 'etihW', 'kcalB']
assert reverse_string_list(['john','amal','joel','george'])==['nhoj','lama','leoj','egroeg']
assert reverse_string_list(['jack','john','mary'])==['kcaj','nhoj','yram']