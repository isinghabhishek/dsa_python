# Trapping Rain Water. Move the pointer with the smaller wall, because that side's water level is bounded by its own max. O(n) time, O(1) space.

def trap(h):
    l, r = 0, len(h) - 1
    lm = rm = water = 0
    while l < r:
        if h[l] < h[r]:
            lm = max(lm, h[l]); water += lm - h[l]; l += 1
        else:
            rm = max(rm, h[r]); water += rm - h[r]; r -= 1
    return water