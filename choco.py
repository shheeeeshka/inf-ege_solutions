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
        return None

def select_menu(options):
    print("\n" + "=" * 30)
    print("ВЫБЕРИТЕ ОПЕРАЦИЮ:")
    print("=" * 30)
    
    for i, option in enumerate(options, 1):
        print(f"{i}. {option}")
    
    while True:
        try:
            choice = int(input("\Ваш выбор (1-5): "))
            if 1 <= choice <= 5:
                return choice - 1
            else:
                print("Пожалуйста, введите число от 1 до 5")
        except ValueError:
            print("Пожалуйста, введите число от 1 до 5")

def get_point_input(prompt, default_point=None):
    print(prompt)
    if default_point:
        print(f"По умолчанию: {default_point} (нажмите Enter для использования)")
    point_str = input("Точка (x,y): ").strip()
    
    if default_point and point_str == "":
        return default_point
    
    point = parse_point(point_str)
    while point is None:
        print("Неверный формат! Используйте формат: (x,y)")
        point_str = input("Точка (x,y): ").strip()
        point = parse_point(point_str)
    
    return point

if __name__ == '__main__':
    DEFAULT_A = -1
    DEFAULT_B = 1
    DEFAULT_P = 751
    DEFAULT_G = (0, 1)
    
    print("=" * 50)
    print("КАЛЬКУЛЯТОР ЭЛЛИПТИЧЕСКОЙ КРИВОЙ")
    print("=" * 50)
    
    print("\nИспользовать параметры по умолчанию?")
    print(f"y² = x³ + {DEFAULT_A}x + {DEFAULT_B} mod {DEFAULT_P}")
    use_default = input("(y/n): ").lower().strip() == 'y'
    
    if use_default:
        a, b, p = DEFAULT_A, DEFAULT_B, DEFAULT_P
        print(f"\nИспользуются параметры по умолчанию:")
        print(f"a = {a}, b = {b}, p = {p}")
    else:
        print("\nВведите параметры кривой:")
        a = int(input("a = "))
        b = int(input("b = "))
        p = int(input("p = "))
    
    menu_options = [
        "Сложение двух точек",
        "Удвоение точки", 
        "Умножение точки на скаляр",
        "Генерация подписи",
        "Проверка подписи"
    ]
    
    selected_index = select_menu(menu_options)
    
    if selected_index == 0:
        print("\n" + "=" * 30)
        print("СЛОЖЕНИЕ ДВУХ ТОЧЕК")
        print("=" * 30)
        
        P = get_point_input("\nВведите первую точку P:")
        Q = get_point_input("\nВведите вторую точку Q:")
        
        R = ec_add(P, Q, a, p)
        print(f"\nP + Q = {R}")
        print(f"Результат на кривой: {is_on_curve(R, a, b, p)}")
        
    elif selected_index == 1:
        print("\n" + "=" * 30)
        print("УДВОЕНИЕ ТОЧКИ")
        print("=" * 30)
        
        P = get_point_input("\nВведите точку P:")
        
        P_double = ec_add(P, P, a, p)
        print(f"\n2P = {P_double}")
        print(f"Результат на кривой: {is_on_curve(P_double, a, b, p)}")
        
    elif selected_index == 2:
        print("\n" + "=" * 30)
        print("УМНОЖЕНИЕ ТОЧКИ НА СКАЛЯР")
        print("=" * 30)
        
        P = get_point_input("\nВведите точку P:")
        k = int(input("\nВведите скаляр k: "))
        
        P_mult = ec_multiply(k, P, a, p)
        print(f"\n{k}P = {P_mult}")
        print(f"Результат на кривой: {is_on_curve(P_mult, a, b, p)}")
        
    elif selected_index == 3:
        print("\n" + "=" * 30)
        print("ГЕНЕРАЦИЯ ПОДПИСИ")
        print("=" * 30)
        
        n = int(input("Порядок точки n = "))
        d = int(input("Секретный ключ d = "))
        e = int(input("Хеш сообщения e = "))
        k = int(input("Случайное число k = "))
        
        G = get_point_input("\nВведите генерирующую точку G:", DEFAULT_G)
        
        kG = ec_multiply(k, G, a, p)
        r = kG[0] % n
        z = mod_inverse(k, n)
        s = z * (e + d * r) % n
        
        print(f"\nПОДПИСЬ: (r, s) = ({r}, {s})")
        
    elif selected_index == 4:
        print("\n" + "=" * 30)
        print("ПРОВЕРКА ПОДПИСИ")
        print("=" * 30)
        
        n = int(input("Порядок точки n = "))
        r = int(input("r = "))
        s = int(input("s = "))
        e = int(input("Хеш сообщения e = "))
        
        G = get_point_input("\nВведите генерирующую точку G:", DEFAULT_G)
        Q = get_point_input("\nВведите открытый ключ Q:")
        
        if not (1 <= r <= n-1 and 1 <= s <= n-1):
            print("Подпись недействительна: r или s вне диапазона")
        else:
            v = mod_inverse(s, n)
            u1 = (e * v) % n
            u2 = (r * v) % n
            X1 = ec_multiply(u1, G, a, p)
            X2 = ec_multiply(u2, Q, a, p)
            X = ec_add(X1, X2, a, p)
            v = X[0] % n
            if v == r:
                print("Подпись действительна")
            else:
                print("Подпись недействительна")
    
    print("\n" + "=" * 50)
    print("ВЫЧИСЛЕНИЯ ЗАВЕРШЕНЫ")
    print("=" * 50)