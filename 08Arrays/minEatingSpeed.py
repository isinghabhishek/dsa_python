# Koko Eating Bananas (binary search on the answer). O(n log max).

def minEatingSpeed(piles, h):
    lo, hi = 1, max(piles)
    while lo < hi:
        m = (lo + hi) // 2
        if sum((p + m - 1) // m for p in piles) <= h: hi = m
        else: lo = m + 1
    return lo