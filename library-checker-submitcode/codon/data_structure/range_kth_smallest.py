# problem: https://judge.yosupo.jp/problem/range_kth_smallest
# include: algorithm_library/codon/data_structure/WaveletMatrix.py


def main():
    nq = ms()
    Q = nq[1]
    wm = WaveletMatrix(ms())
    ans: list[str] = []
    for _ in range(Q):
        q = ms()
        ans.append(str(wm.kth_smallest(q[0], q[1], q[2])))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
