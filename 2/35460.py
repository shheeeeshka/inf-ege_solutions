print("x y w z F")
for x in range(2):
	for y in range(2):
		for w in range(2):
			for z in range(2):
				F = not ((x or y) <= (z and w)) and (x <= w)
				if F == 1:
					print(x, y, w, z, F)