def sort_by_first_element_occurrence(tuples_list):
    """
    Sorts a list of tuples based on the frequency of their first element.
    Tuples with less frequent first elements come first.
    If frequencies are equal, maintains original relative order (stable sort).
    
    Args:
        tuples_list (list): List of tuples to be sorted.
        
    Returns:
        list: Sorted list of tuples.
    """
    from collections import Counter
    
    # Count occurrences of the first element in each tuple
    counts = Counter(t[0] for t in tuples_list)
    
    # Sort based on the count (frequency) of the first element
    sorted_tuples = sorted(tuples_list, key=lambda x: counts[x[0]])
    
    return sorted_tuples

assert sort_on_occurence([(1, 'Jake'), (2, 'Bob'), (1, 'Cara')]) == [(1, 'Jake', 'Cara', 2), (2, 'Bob', 1)]
assert sort_on_occurence([('b', 'ball'), ('a', 'arm'), ('b', 'b'), ('a', 'ant')]) == [('b', 'ball', 'b', 2), ('a', 'arm', 'ant', 2)]
assert sort_on_occurence([(2, 'Mark'), (3, 'Maze'), (2, 'Sara')]) == [(2, 'Mark', 'Sara', 2), (3, 'Maze', 1)]