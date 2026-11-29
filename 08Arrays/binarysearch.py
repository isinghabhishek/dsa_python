def binary_search(num, key):
	start = 0
	end = len(num) - 1
	while start <= end:
		mid = (start + end)//2
		if(num[mid] == key):
			return mid
		if(num[mid] < key):
			start = mid + 1
		else:
			end = mid - 1
	return -1