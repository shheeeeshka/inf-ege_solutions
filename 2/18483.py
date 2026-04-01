print('x y z w F')
for x in range(2):
    for y in range(2):
        for z in range(2):
            for w in range(2):
                f = ((y <= w) == (x <= (not z))) and (x or w)
                if f == 1:
                    print(x, y, z, w, int(f))