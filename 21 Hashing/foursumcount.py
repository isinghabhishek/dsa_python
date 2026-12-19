# 4Sum II. Split into two halves and count pair sums. O(n²) instead of O(n⁴).

def fourSumCount(A, B, C, D):
    ab = Counter(a + b for a in A for b in B)
    return sum(ab[-(c + d)] for c in C for d in D)