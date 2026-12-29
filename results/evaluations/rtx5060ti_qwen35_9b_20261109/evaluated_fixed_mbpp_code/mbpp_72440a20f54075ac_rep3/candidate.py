def sort_by_first_element_occurrence(tuples_list):
    from collections import Counter
    
    if not tuples_list:
        return []
    
    # Count occurrences of the first element in each tuple
    first_elements = [t[0] for t in tuples_list]
    counts = Counter(first_elements)
    
    # Sort based on occurrence count (ascending), then by original order for ties
    # We use a stable sort approach: sort by (-count, index) to maintain stability for equal counts
    indexed_tuples = list(enumerate(tuples_list))
    sorted_indexed = sorted(indexed_tuples, key=lambda x: (-counts[x[1][0]], x[0]))
    
    return [t for _, t in sorted_indexed]

# Example usage:
# data = [(3, 'a'), (1, 'b'), (2, 'c'), (3, 'd'), (1, 'e')]
# result = sort_by_first_element_occurrence(data)
# print(result)  # Output based on occurrence counts

assert sort_on_occurence([(1, 'Jake'), (2, 'Bob'), (1, 'Cara')]) == [(1, 'Jake', 'Cara', 2), (2, 'Bob', 1)]
assert sort_on_occurence([('b', 'ball'), ('a', 'arm'), ('b', 'b'), ('a', 'ant')]) == [('b', 'ball', 'b', 2), ('a', 'arm', 'ant', 2)]
assert sort_on_occurence([(2, 'Mark'), (3, 'Maze'), (2, 'Sara')]) == [(2, 'Mark', 'Sara', 2), (3, 'Maze', 1)]