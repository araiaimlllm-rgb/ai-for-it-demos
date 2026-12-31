"""The buggy version from the video. Run it, then ask an AI about the bug with context, task and format."""


def apply_discount(price, percent):
    return price - price * percent / 10


if __name__ == "__main__":
    print(apply_discount(50, 20))  # expected 40, prints -50
