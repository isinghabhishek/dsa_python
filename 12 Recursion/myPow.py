# Pow(x, n). Halve the exponent each call. O(log n).

def myPow(x, n):
    if n < 0: return 1 / myPow(x, -n)
    if n == 0: return 1
    half = myPow(x, n // 2)
    return half * half * (x if n % 2 else 1)