# Group Anagrams. Use a 26-count tuple as the key instead of sorting 
# each word. O(n·k), where k is the word length.

from collections import defaultdict


def groupAnagrams(strs):
    d = defaultdict(list)
    for s in strs:
        cnt = [0] * 26
        for c in s: cnt[ord(c) - 97] += 1
        d[tuple(cnt)].append(s)
    return list(d.values())