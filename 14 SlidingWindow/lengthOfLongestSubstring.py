# Longest Substring Without Repeating Characters. Store each character's last index and jump l forward directly. O(n).

def lengthOfLongestSubstring(s):
    last = {}; l = best = 0
    for r, c in enumerate(s):
        if c in last and last[c] >= l: l = last[c] + 1
        last[c] = r
        best = max(best, r - l + 1)
    return best