# problem: https://judge.yosupo.jp/problem/static_range_count_distinct
# include: algorithm_library/python/data_structure/WaveletMatrix.py


def main():
    N, Q = map(int, readline().split())
    last = {}
    prev = []
    for i, x in enumerate(map(int, readline().split())):
        prev.append(last.get(x, -1))
        last[x] = i
    wm = WaveletMatrix(prev)
    ans = []
    for _ in range(Q):
        l, r = map(int, readline().split())
        # 直前の出現位置が l 未満なら、この区間での最初の出現。
        ans.append(str(wm.count_lt(l, r, l)))
    sys.stdout.write("\n".join(ans) + ("\n" if ans else ""))


if __name__ == "__main__":
    main()
