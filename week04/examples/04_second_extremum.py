def second_largest(numbers):
    """
    Находит второй максимум за один проход.
    Повторяющиеся значения учитываются: для [9, 9, 4] ответ равен 9.
    """
    iterator = iter(numbers)

    try:
        first = next(iterator)
        second = next(iterator)
    except StopIteration:
        raise ValueError("Нужно не менее двух чисел")

    if second > first:
        first, second = second, first

    for number in iterator:
        if number > first:
            second = first
            first = number
        elif number > second:
            second = number

    return second


if __name__ == "__main__":
    values = [4, 11, 7, 11, 3, 9]
    print("Последовательность:", values)
    print("Второй максимум:", second_largest(values))
