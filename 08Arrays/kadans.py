def kadans(nums):
	ms = float("Inf")
	cs = 0
	for n in nums:
		cs = cs + n
		ms = max(ms, cs)
		if cs < 0:
			cs = 0
	return ms