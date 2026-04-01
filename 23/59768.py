def f(n, finish):
    if n == finish:
        return 1
    if n > finish or n == 17:
        return 0
    return f(n+1, finish) + f(n+2, finish) + f(n*3, finish)

print(f(3, 10) * f(10, 25))