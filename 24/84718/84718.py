s = open("24.txt").readline()

digits = "1234567890"
res = list()
num = list()

for i in range(len(s) - 1):
    if s[i] not in digits and s[i+1] in digits:
        num.append(i)

for i in range(len(num)-10000):
    t = s[num[i]:num[i+10000]]
    n = 0
    while not (t[-1] not in digits and t[-2] in digits):
        n += 1
        t = s[num[i]:num[i+10000] - n]
    res.append(len(t) + 1)

print(f'min={min(res)} max={max(res)}')