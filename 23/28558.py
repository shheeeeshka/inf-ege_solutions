def f(n, finish):
    if n == finish:
        return 1
    if n > finish:
        return 0
    return f(n+2, finish) + f(n*2, finish)

print(f(1, 16) * f(16, 34))