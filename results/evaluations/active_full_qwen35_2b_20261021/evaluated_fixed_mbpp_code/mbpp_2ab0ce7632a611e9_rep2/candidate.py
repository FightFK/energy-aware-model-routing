def max_element_of_records(records):
    """
    Find the maximum element among all elements in the given list of tuples.

    Parameters:
        records (list[tuple]): List of tuples where each tuple contains at least one element.

    Returns:
        The largest value found across all elements in the records.

    Raises:
        ValueError: If the input is empty or contains no valid tuples with elements.
    """
    if not records:
        raise ValueError("Input list of records cannot be empty.")

    max_val = None
    for record in records:
        if not isinstance(record, tuple):
            raise ValueError("All records must be tuples.")
        if len(record) == 0:
            raise ValueError("Each record must contain at least one element.")
        val = record[0]
        if max_val is None or val > max_val:
            max_val = val

    return max_val

assert find_max([(2, 4), (6, 7), (5, 1), (6, 10), (8, 7)]) == 10
assert find_max([(3, 5), (7, 8), (6, 2), (7, 11), (9, 8)]) == 11
assert find_max([(4, 6), (8, 9), (7, 3), (8, 12), (10, 9)]) == 12