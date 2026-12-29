def longest_common_subsequence(seq1, seq2):
    """
    Find the longest common subsequence (LCS) of two sequences.
    
    Args:
        seq1 (list or str): First sequence.
        seq2 (list or str): Second sequence.
        
    Returns:
        list: The longest common subsequence as a list of elements.
    """
    m, n = len(seq1), len(seq2)
    
    # Create a 2D DP table
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Fill the DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if seq1[i - 1] == seq2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    # Reconstruct the LCS from the DP table
    lcs_length = dp[m][n]
    lcs = []
    i, j = m, n
    
    while i > 0 and j > 0:
        if seq1[i - 1] == seq2[j - 1]:
            lcs.append(seq1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    
    # Reverse to get the correct order
    lcs.reverse()
    
    return lcs

assert longest_common_subsequence("AGGTAB" , "GXTXAYB", 6, 7) == 4
assert longest_common_subsequence("ABCDGH" , "AEDFHR", 6, 6) == 3
assert longest_common_subsequence("AXYT" , "AYZX", 4, 4) == 2