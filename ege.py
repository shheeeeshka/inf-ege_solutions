# print('x  y  z  w f')
# for x in 0, 1:
#     for y in 0, 1:
#         for z in 0, 1:
#             for w in 0, 1:
#                 f = (x == (not (w == y))) or (w == (y <= z))
#                 if f:
#                     print(f"{x}  {y}  {z}  {w} {f}")


# def toBase(n, b):
#     if n == 0:
#         return "0"
#     res = ""
#     while n:
#         res += str(n % b)
#         n //= b
#     return res[::-1]

# for n in range(100):
#     dv = toBase(n, 2)
#     summ = sum(map(int, str(dv)))
#     ost = summ % 2
#     dv += str(summ)
#     dv = toBase(dv, 2)
#     summ = sum(map(int, str(dv)))
#     ost = summ % 2
#     dv += str(summ)
    
#     if dv > 123:
#         print(n, dv)
#         break


# 25
# for n in range(350_301, 350_301 + 1000):
#     deliteli = []
#     for j in range(2, n):
#         if n % j == 0:
#             deliteli.append(j)
#     if len(deliteli) > 0 and sum(deliteli) % 13 == 0:
#         print(n, sum(deliteli)//13)

c = 0
for n in range(800_001, 800_001 + 100):
    for j in range(19, n, 10):
        if n % j == 0:
            print(n, j)
            c+=1
            break
    if c >= 5:
        break