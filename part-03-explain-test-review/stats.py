"""A toy statistics function used in Part 3 (explain, test, review). Made up."""


def average(numbers):
    """Return the average of a list of numbers. An empty list raises ValueError."""
    if not numbers:
        raise ValueError("average() needs at least one number")
    return sum(numbers) / len(numbers)
