# Combination Sum. Sort first so you can break early, and reuse the same index to allow repeats.

def combinationSum(c, target):
    c.sort(); res, path = [], []
    def bt(i, rem):
        if rem == 0: res.append(path[:]); return
        for j in range(i, len(c)):
            if c[j] > rem: break
            path.append(c[j]); bt(j, rem - c[j]); path.pop()
    bt(0, target); return res