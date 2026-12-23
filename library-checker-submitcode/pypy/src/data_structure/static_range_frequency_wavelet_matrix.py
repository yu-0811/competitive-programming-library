# problem: https://judge.yosupo.jp/problem/static_range_frequency
# include: algorithm_library/python/data_structure/WaveletMatrix.py


def main():
    N, Q = map(int, readline().split())
    wm = WaveletMatrix(list(map(int, readline().split())))
    ans = []
    for _ in range(Q):
        l, r, x = map(int, readline().split())
        ans.append(str(wm.count(l, r, x)))
    sys.stdout.write("\n".join(ans) + ("\n" if ans else ""))


if __name__ == "__main__":
    main()
