# 245 690; 245 756
def isPrime(x):
    for i in range(1, round(x**0.5)): # sqrt(x)
        if i > 1 and i < x and x % i == 0:
            return False
    return True

c = 1
for n in range(245_690, 245_756):
    if isPrime(n):
        print(c, n)
    c += 1