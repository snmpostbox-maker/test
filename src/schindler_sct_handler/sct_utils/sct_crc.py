from functools import reduce


def calc_checksum(content):
    return reduce(lambda x, y: x ^ y, content, 0)
