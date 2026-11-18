def gcd_subtraction(a, b):
    """НОД положительных целых чисел через вычитание."""
    if a <= 0 or b <= 0:
        raise ValueError("Оба числа должны быть положительными")

    while a != b:
        if a > b:
            a -= b
        else:
            b -= a

    return a


def gcd_remainder(a, b):
    """НОД через последовательное взятие остатка от деления."""
    a, b = abs(a), abs(b)

    while b != 0:
        a, b = b, a % b

    return a


def gcd_recursive(a, b):
    """Рекурсивная реализация алгоритма Евклида."""
    a, b = abs(a), abs(b)

    if b == 0:
        return a

    return gcd_recursive(b, a % b)


if __name__ == "__main__":
    a, b = 36, 24

    print("Вычитание:", gcd_subtraction(a, b))
    print("Остаток от деления:", gcd_remainder(a, b))
    print("Рекурсия:", gcd_recursive(a, b))
