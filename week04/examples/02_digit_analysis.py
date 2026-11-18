def digit_sum(number):
    """Сумма цифр неотрицательного целого числа."""
    number = abs(number)
    total = 0

    while number > 0:
        total += number % 10
        number //= 10

    return total


def reverse_number(number):
    """Переворачивает запись неотрицательного целого числа."""
    number = abs(number)
    result = 0

    while number > 0:
        result = result * 10 + number % 10
        number //= 10

    return result


def digit_from_right(number, position):
    """Возвращает цифру с заданной позиции справа; позиция начинается с 1."""
    if position < 1:
        raise ValueError("Позиция должна быть положительной")

    return abs(number) // (10 ** (position - 1)) % 10


if __name__ == "__main__":
    number = 15328

    print("Число:", number)
    print("Сумма цифр:", digit_sum(number))
    print("Перевёрнутое число:", reverse_number(number))
    print("Третья цифра справа:", digit_from_right(number, 3))
