from random import randint


class MultisetHash:
    def __init__(self, a: list[T], b: list[T], T: type):
        self.mod = (1 << 61) - 1
        values: dict[T, int] = {}
        self.hashA = [0]
        self.hashB = [0]
        for data, prefix in ((a, self.hashA), (b, self.hashB)):
            for x in data:
                if x not in values:
                    values[x] = randint(1, self.mod - 1)
                prefix.append((prefix[-1] + values[x]) % self.mod)

    def isEqual(s, al: int, ar: int, bl: int, br: int) -> bool:
        diff = s.hashA[ar] - s.hashA[al] - s.hashB[br] + s.hashB[bl]
        return diff % s.mod == 0
