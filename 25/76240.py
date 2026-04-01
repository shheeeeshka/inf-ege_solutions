def f(x):
    res = set()
    for n in range(2, int(x**0.5) + 1):
        if x % n == 0:
            res.add(n)
            res.add(x//n)
    return sum(res) // len(res) if len(res) > 0 else 0

k = 750000
n = 0

while n < 5:
    k+=1
    r = f(k)
    if r%7==6:
        print(k, r)
        n+=1