# from itertools import *


# cnt = 0
# for i in product("0123456", repeat=5):
#     chisl = "".join(i)
#     if chisl[0] ==not in "0246" and chisl[-1] != "1" and chisl[-1] != "5" and chisl.count("3") <= 1:
#         # print(chisl)
#         cnt += 1
# print(cnt)


            
# for n in range(1, 10000):
#     n2 = bin(n)[2:]
#     if n % 2 == 0:
#         n2 += '0'
#     else:
#         n2 += '1'
#     if n2.count('1') % 3 == 0:
#         n2 = '11' + n2[2:]
#     else:
#         n2 = '10' + n2[2:]
#     r = int(n2, 2)
#     if r >= 416:
#         print(n)
#         break

# users = {
#     'user1': 'password1',
#     'user2': 'password2',
#     'admin': 'adminpass'
# }

# print(list(users.values()))

def to_base(n, base):
    digits = '0123456789ABCDEF'
    result = ''
    while n > 0:
        result = result + str(digits[n % base])
        n //= base # целочисленное деление
    return result[::-1] # переворачиваем строку

# print(to_base(9, 2))

# a = []
for n in range(1, 10000):
    chisl_v_3 = to_base(n, 3)
    
    if n % 3 == 0:
        chisl_v_3 += chisl_v_3[-2:]
    else:
        chisl_v_3 += to_base((n % 3) * 5, 3)
    r = int(chisl_v_3, 3)
    
    if r <= 173:
        print(r)
        break
        # a.append(r)
        
# print(max(a))
        
# print(max(a))
# print(len(a))
# a = [1, 2, 3, 4, 5]

# result = map(str, a)
# print('Результат без list',result)
# print('Результат с list', list(result))


# 5! = 1 · 2 · 3 · 4 · 5 = 120

def fact(x):
    if x == 1:
        return 1
    
    return x * fact(x - 1)

c = [5, 7, 3, 6, 2, 8, 4, 1]
print(list(map(lambda a: a ** 2, c)))