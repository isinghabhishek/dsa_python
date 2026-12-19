# Permutations. Swap in place instead of using a used array. O(n·n!).

def permute(nums):
    res = []
    def bt(i):
        if i == len(nums): res.append(nums[:]); return
        for j in range(i, len(nums)):
            nums[i], nums[j] = nums[j], nums[i]
            bt(i + 1)
            nums[i], nums[j] = nums[j], nums[i]
    bt(0); return res