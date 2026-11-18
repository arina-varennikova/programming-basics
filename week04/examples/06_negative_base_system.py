def to_negative_base(number, base=-2):
    """Переводит целое число в систему с отрицательным основанием."""
    if not -10 <= base <= -2:
        raise ValueError("Основание должно быть от -2 до -10")

    if number == 0:
        return "0"

    digits = []
    while number != 0:
        quotient, remainder = divmod(number, base)

        # Остаток должен быть неотрицательным.
        if remainder < 0:
            quotient += 1
            remainder -= base

        digits.append(str(remainder))
        number = quotient

    return "".join(reversed(digits))


def from_negative_base(number_string, base=-2):
    """Переводит запись из системы с отрицательным основанием в десятичную."""
    if not -10 <= base <= -2:
        raise ValueError("Основание должно быть от -2 до -10")

    result = 0
    digit_limit = abs(base)

    for symbol in number_string:
        digit = int(symbol)
        if not 0 <= digit < digit_limit:
            raise ValueError("Цифра не подходит для выбранного основания")
        result = result * base + digit

    return result


if __name__ == "__main__":
    for number in (-13, -5, -1, 0, 1, 5, 13):
        representation = to_negative_base(number, -2)
        restored = from_negative_base(representation, -2)
        print(f"{number:>3} -> {representation:>6}_(-2) -> {restored:>3}")
