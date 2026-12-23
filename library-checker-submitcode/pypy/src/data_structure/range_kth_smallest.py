# problem: https://judge.yosupo.jp/problem/range_kth_smallest
# include: algorithm_library/python/data_structure/WaveletMatrix.py


def main():
    N, Q = map(int, readline().split())
    wm = WaveletMatrix(list(map(int, readline().split())))
    ans = []
    for _ in range(Q):
        l, r, k = map(int, readline().split())
        ans.append(str(wm.kth_smallest(l, r, k)))
    sys.stdout.write("\n".join(ans) + ("\n" if ans else ""))


if __name__ == "__main__":
    main()
