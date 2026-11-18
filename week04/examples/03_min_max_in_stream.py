def find_min_max(numbers):
    """Находит минимум и максимум за один проход по последовательности."""
    iterator = iter(numbers)

    try:
        first = next(iterator)
    except StopIteration:
        raise ValueError("Последовательность не должна быть пустой")

    minimum = maximum = first

    for number in iterator:
        if number < minimum:
            minimum = number
        if number > maximum:
            maximum = number

    return minimum, maximum


if __name__ == "__main__":
    values = [7, -3, 12, 4, 0, 12, -8, 5]
    minimum, maximum = find_min_max(values)

    print("Последовательность:", values)
    print("Минимум:", minimum)
    print("Максимум:", maximum)
