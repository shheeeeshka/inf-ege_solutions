def g(start, end):
    if start > end or start == 12:
        return 0
    if start == end:
        return 1
    return g(start + 1, end) + g(start + 2, end) + g(start * 3, end)

print(g(2, 9) * g(9, 19))