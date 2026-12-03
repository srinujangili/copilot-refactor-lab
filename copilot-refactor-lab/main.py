# Refactored bubble sort function
def bubble_sort(arr):
    """Sort a list in place using the bubble sort algorithm.

    Args:
        arr: A list whose elements support comparison.

    Returns:
        The sorted list. The input list is modified and returned.
    """
    n = len(arr)

    for i in range(n):
        swapped = False

        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr

# Simplified sum_of_squares function
def sum_of_squares(numbers):
    """Calculate the sum of the squares of an iterable of numbers.

    Args:
        numbers: An iterable containing numbers.

    Returns:
        The sum of each number squared.
    """
    return sum(x ** 2 for x in numbers)