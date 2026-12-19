# Longest Consecutive Sequence. Only start counting from a number with no predecessor in the set. O(n).

def longestConsecutive(nums):
    S = set(nums); best = 0
    for x in S:
        if x - 1 not in S:
            y = x
            while y + 1 in S: y += 1
            best = max(best, y - x + 1)
    return best