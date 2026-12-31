"""The first version from the video. Run it with an empty list to see the crash, then ask an AI to review it."""


def average(numbers):
    return sum(numbers) / len(numbers)


if __name__ == "__main__":
    print(average([1, 2, 3]))  # 2.0
    print(average([]))  # ZeroDivisionError
