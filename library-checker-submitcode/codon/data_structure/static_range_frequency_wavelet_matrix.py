# problem: https://judge.yosupo.jp/problem/static_range_frequency
# include: algorithm_library/codon/data_structure/WaveletMatrix.py


def main():
    nq = ms()
    Q = nq[1]
    wm = WaveletMatrix(ms())
    ans: list[str] = []
    for _ in range(Q):
        q = ms()
        ans.append(str(wm.count(q[0], q[1], q[2])))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
