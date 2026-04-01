s = open("24.txt").readline()
chisla = "0123456789"
t = ""
res = list()

for i in s:
    if i in chisla:
        t += i
    elif t != "":
        check = all([j in t for j in chisla])
        if check:
            res.append(len(t))
        t = ""

print(max(res))