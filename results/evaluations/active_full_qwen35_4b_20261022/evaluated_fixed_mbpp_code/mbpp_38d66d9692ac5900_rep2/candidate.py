def max_frequency_item(lst):
    if not lst:
        return None
    
    from collections import Counter
    counter = Counter(lst)
    
    # Find the item with the highest count
    max_freq_item = max(counter.keys(), key=lambda x: counter[x])
    return max_freq_item

assert max_occurrences([2,3,8,4,7,9,8,2,6,5,1,6,1,2,3,2,4,6,9,1,2])==(2, 5)
assert max_occurrences([2,3,8,4,7,9,8,7,9,15,14,10,12,13,16,16,18])==(8, 2)
assert max_occurrences([10,20,20,30,40,90,80,50,30,20,50,10])==(20, 3)