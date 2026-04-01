# ================= для одной кучи =======================

# def f(stones, moves):
#     if stones >= 51: return moves % 2 == 0 # условие победы
#     if moves == 0: return 0
#     h = [f(stones + 1, moves - 1), f(stones + 4, moves - 1), f(stones*2, moves-1)] # ходы
#     return any(h) if moves % 2 != 0 else all(h)

# print('[19]', [s for s in range(1, 51) if f(s, 2)])
# print('[20]', [s for s in range(1, 51) if not f(s, 1) and f(s, 3)])
# print('[21]', [s for s in range(1, 51) if not f(s, 2) and f(s, 4)])

# ================== для двух куч ========================

def f(a, b, moves):
    if a * b >= 63: return moves % 2 == 0 # условие победы
    if moves == 0: return 0
    h = [f(a + 1, b, moves - 1), f(a, b + 1, moves - 1), f(a*2, b, moves-1), f(a, b*2, moves-1)] # ходы
    return any(h) if moves % 2 != 0 else all(h)

print('[19]', [s for s in range(1, 51) if f(2, s, 2)])
print('[20]', [s for s in range(1, 51) if not f(2, s, 1) and f(2, s, 3)])
print('[21]', [s for s in range(1, 51) if not f(2, s, 2) and f(2, s, 4)])