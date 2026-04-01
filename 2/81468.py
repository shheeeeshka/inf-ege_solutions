print('w z y x f')
for w in range(0, 2):
    for z in range(0, 2):
        for y in range(0, 2):
            for x in range(0, 2):
                f = z or (z == w) or (not (y <= x))
                if f == 0:
                    print(w, z, y, x, int(f))