def sort_by_first_element(lst):
    """
    Sorts a list of tuples based on the first element of each tuple.
    
    Parameters:
        lst (list of tuple): List of tuples to be sorted.
        
    Returns:
        list of tuple: New list sorted by the first element of each tuple.
    """
    return sorted(lst, key=lambda x: x[0])

assert sort_on_occurence([(1, 'Jake'), (2, 'Bob'), (1, 'Cara')]) == [(1, 'Jake', 'Cara', 2), (2, 'Bob', 1)]
assert sort_on_occurence([('b', 'ball'), ('a', 'arm'), ('b', 'b'), ('a', 'ant')]) == [('b', 'ball', 'b', 2), ('a', 'arm', 'ant', 2)]
assert sort_on_occurence([(2, 'Mark'), (3, 'Maze'), (2, 'Sara')]) == [(2, 'Mark', 'Sara', 2), (3, 'Maze', 1)]