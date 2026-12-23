# problem: https://judge.yosupo.jp/problem/static_range_frequency
# include: algorithm_library/codon/data_structure/MargeSortTree.py


def main():
    nq = ms()
    q = nq[1]
    count = range_frequency(ms())
    ans: list[str] = []
    for _ in range(q):
        qr = ms()
        ans.append(str(count(qr[0], qr[1], qr[2])))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
