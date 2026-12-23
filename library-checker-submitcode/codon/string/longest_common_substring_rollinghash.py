# problem: https://judge.yosupo.jp/problem/longest_common_substring
# include: algorithm_library/codon/string/RollingHash.py


def main():
    S = input()
    T = input()
    left = RollingHash(S)
    right = RollingHash(T)
    n, m = len(S), len(T)

    def find(length: int) -> tuple[int, int]:
        positions: dict[int, int] = {}
        for i in range(n - length + 1):
            positions[left.get_hash(i, i + length)] = i
        for j in range(m - length + 1):
            key = right.get_hash(j, j + length)
            if key in positions:
                return (positions[key], j)
        return (-1, -1)

    lo, hi = 0, min(n, m) + 1
    a = b = 0
    while hi - lo > 1:
        length = (lo + hi) // 2
        pa, pb = find(length)
        if pa == -1:
            hi = length
        else:
            lo = length
            a, b = pa, pb
    sys.stdout.write(f"{a} {a + lo} {b} {b + lo}\n")


if __name__ == "__main__":
    main()
