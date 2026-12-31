"""A toy shop price function used in Part 2 (prompts). All made up."""


def apply_discount(price, percent):
    """Return the price after taking percent off. apply_discount(50, 20) is 40."""
    return price - price * percent / 100
