# Minimum Window Substring. Use a missing counter so you never rescan the counts. O(n + m).

from numpy import inf


def minWindow(s, t):
    need = Counter(t); missing = len(t); l = 0
    best = (inf, 0, 0)
    for r, c in enumerate(s):
        if need[c] > 0: missing -= 1
        need[c] -= 1
        if missing == 0:
            while need[s[l]] < 0:          # shrink redundant chars
                need[s[l]] += 1; l += 1
            if r - l + 1 < best[0]: best = (r - l + 1, l, r)
            need[s[l]] += 1; missing += 1; l += 1
    return "" if best[0] == inf else s[best[1]:best[2] + 1]