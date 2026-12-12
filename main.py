"""Small examples of list sorting and numeric aggregation."""


def bubble_sort(values):
    """Sort a list of values in ascending order in place.

    Args:
        values: The list of comparable values to sort.

    Returns:
        The sorted list, the same object passed as ``values``.
    """
    # This function has been refactored.
    n = len(values)
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if not swapped:
            break
    return values


# This function has been simplified.
def sum_of_squares(numbers):
    """Return the sum of the squares of the supplied numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(n * n for n in numbers)