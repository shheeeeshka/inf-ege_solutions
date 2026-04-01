def f(start, finish):
    if start > finish:
        return 0
    if start == finish:
        return 1
    return f(start + 1, finish) + f(start * 2, finish)

print(f(1, 10) * f(10, 20))