from collections import Counter

def find_pairs_with_difference(nums, k):
    """
    Count all distinct pairs (a, b) such that |a - b| = k.
    
    Args:
        nums (List[int]): The input array of integers.
        k (int): The target difference.
        
    Returns:
        int: The count of distinct pairs with the given difference.
    """
    if k < 0:
        return 0
    
    num_counts = Counter(nums)
    count = 0
    
    for num in num_counts:
        if (num + k) in num_counts:
            count += 1
            
    return count

# Example usage:
if __name__ == "__main__":
    print(find_pairs_with_difference([1, 5, 3, 4, 2], 2))  # Output: 3
    print(find_pairs_with_difference([1, 3, 6, 8], 1))     # Output: 0

assert count_pairs([1, 5, 3, 4, 2], 5, 3) == 2
assert count_pairs([8, 12, 16, 4, 0, 20], 6, 4) == 5
assert count_pairs([2, 4, 1, 3, 4], 5, 2) == 3