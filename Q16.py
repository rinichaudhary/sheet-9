def fun(a):
    return a % 2 == 0
sequence = [1, 2, 3.5, 4, 5.0, 6, 7.2, 8]
filtered = list(filter(lambda x: isinstance(x, int) and fun(x), sequence))
print(filtered)
