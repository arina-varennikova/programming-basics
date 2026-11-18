def to_decimal(digits):
    """Переводит список разрядов основания 60 в десятичное число."""
    if not digits:
        raise ValueError("Нужен хотя бы один разряд")

    result = 0
    for digit in digits:
        if not 0 <= digit < 60:
            raise ValueError("Каждый разряд должен быть от 0 до 59")
        result = result * 60 + digit

    return result


def from_decimal(number):
    """Переводит неотрицательное целое число в список разрядов основания 60."""
    if number < 0:
        raise ValueError("Ожидается неотрицательное число")

    if number == 0:
        return [0]

    digits = []
    while number > 0:
        number, remainder = divmod(number, 60)
        digits.append(remainder)

    return digits[::-1]


def format_sexagesimal(digits):
    """Записывает разряды через двоеточие."""
    return ":".join(map(str, digits))


if __name__ == "__main__":
    digits = [1, 2, 3]
    decimal_number = to_decimal(digits)

    print("1:2:3 в десятичной системе:", decimal_number)
    print("3723 в шестидесятеричной системе:",
          format_sexagesimal(from_decimal(3723)))
