# problem: https://judge.yosupo.jp/problem/static_range_count_distinct
# include: algorithm_library/codon/data_structure/WaveletMatrix.py


def main():
    nq = ms()
    Q = nq[1]
    last: dict[int, int] = {}
    prev: list[int] = []
    for i, x in enumerate(ms()):
        prev.append(last.get(x, -1))
        last[x] = i
    wm = WaveletMatrix(prev)
    ans: list[str] = []
    for _ in range(Q):
        q = ms()
        l, r = q[0], q[1]
        # 直前の出現位置が l 未満なら、この区間での最初の出現。
        ans.append(str(wm.count_lt(l, r, l)))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
