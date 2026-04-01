def mod_inverse(a, p):
    old_r, r = a, p
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    return old_s % p

def ec_add(P, Q, a, p):
    if P == (None, None):
        return Q
    if Q == (None, None):
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and y1 != y2:
        return (None, None)
    if P == Q:
        numerator = (3 * x1*x1 + a) % p
        denominator = (2 * y1) % p
    else:
        numerator = (y2 - y1) % p
        denominator = (x2 - x1) % p
    if denominator == 0:
        return (None, None)
    inv_denom = mod_inverse(denominator, p)
    lam = (numerator * inv_denom) % p
    x3 = (lam*lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)

def ec_multiply(k, P, a, p):
    result = (None, None)
    current = P
    while k > 0:
        if k % 2 == 1:
            result = ec_add(result, current, a, p)
        current = ec_add(current, current, a, p)
        k = k // 2
    return result

def is_on_curve(point, a, b, p):
    if point == (None, None):
        return True
    x, y = point
    left = (y*y) % p
    right = (x*x*x + a*x + b) % p
    return left == right

def parse_point(input_str):
    try:
        input_str = input_str.replace('(', '').replace(')', '').replace(' ', '')
        x, y = map(int, input_str.split(','))
        return (x, y)
    except:
        print("Ошибка! Неверный формат точки. Используйте формат: (x,y)")
        return None

if __name__ == '__main__':
    print("=" * 50)
    print("КАЛЬКУЛЯТОР ЭЛЛИПТИЧЕСКОЙ КРИВОЙ")
    print("=" * 50)
    
    print("\nВведите параметры кривой:")
    print("Формат: y² = x³ + ax + b mod p")
    a = int(input("a = "))
    b = int(input("b = "))
    p = int(input("p = "))
    
    print("\n" + "=" * 30)
    
    print("\nВыберите операцию:")
    print("1 - Сложение двух точек")
    print("2 - Удвоение точки")
    print("3 - Умножение точки на скаляр")
    print("4 - Все операции (демонстрация)")
    
    choice = input("Ваш выбор (1-4): ")
    
    print("\n" + "=" * 30)
    
    if choice in ['1', '2', '3', '4']:
        if choice in ['1', '4']:
            print("\nВведите первую точку:")
            print("Формат: (x,y) например: (7,11)")
            P_str = input("P = ")
            P = parse_point(P_str)
            if P is None:
                exit()
            
            print("\nВведите вторую точку:")
            Q_str = input("Q = ")
            Q = parse_point(Q_str)
            if Q is None:
                exit()
        
        if choice in ['2', '3', '4']:
            if choice != '4':
                print("\nВведите точку:")
                print("Формат: (x,y) например: (7,11)")
                P_str = input("P = ")
                P = parse_point(P_str)
                if P is None:
                    exit()
            
            if choice == '3':
                k = int(input("\nВведите скаляр k: "))
        
        print("\n" + "=" * 30)
        print("РЕЗУЛЬТАТЫ:")
        print("=" * 30)
        
        if choice in ['1', '4']:
            print(f"\nПроверка точек на кривой:")
            print(f"P = {P} на кривой: {is_on_curve(P, a, b, p)}")
            print(f"Q = {Q} на кривой: {is_on_curve(Q, a, b, p)}")
        
        if choice in ['2', '3', '4']:
            print(f"\nПроверка точки на кривой:")
            print(f"P = {P} на кривой: {is_on_curve(P, a, b, p)}")
        
        if choice == '1' or choice == '4':
            R = ec_add(P, Q, a, p)
            print(f"\nP + Q = {R}")
            print(f"Результат на кривой: {is_on_curve(R, a, b, p)}")
        
        if choice == '2' or choice == '4':
            P_double = ec_add(P, P, a, p)
            print(f"\n2P = {P_double}")
            print(f"Результат на кривой: {is_on_curve(P_double, a, b, p)}")
        
        if choice == '3' or choice == '4':
            if choice == '4':
                k = 3
                print(f"\nУмножение на k=3 (демо):")
            P_mult = ec_multiply(k, P, a, p)
            print(f"\n{k}P = {P_mult}")
            print(f"Результат на кривой: {is_on_curve(P_mult, a, b, p)}")
    
    else:
        print("Неверный выбор операции!")
    
    print("\n" + "=" * 50)
    print("ВЫЧИСЛЕНИЯ ЗАВЕРШЕНЫ")
    print("=" * 50)