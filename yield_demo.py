"""
Works like return but goes on (?)
"""


def infinite_sequence():

    x = 1
    while True:
        yield x
        x *= 2


if __name__ == "__main__":
    s = infinite_sequence()
    for _ in range(10):
        print(next(s))
