def find_max_length_lists(list_of_lists):
    if not list_of_lists:
        return []
    
    max_len = 0
    result = []
    
    for sublist in list_of_lists:
        if len(sublist) > max_len:
            max_len = len(sublist)
            result = [sublist]
        elif len(sublist) == max_len:
            result.append(sublist)
    
    return result

assert max_length([[0], [1, 3], [5, 7], [9, 11], [13, 15, 17]])==(3, [13, 15, 17])
assert max_length([[1], [5, 7], [10, 12, 14,15]])==(4, [10, 12, 14,15])
assert max_length([[5], [15,20,25]])==(3, [15,20,25])