# problem: https://judge.yosupo.jp/problem/static_range_frequency
# include: algorithm_library/codon/data_structure/MargeSortTree.py


def main():
    nq = ms()
    Q = nq[1]
    tree = MergeSortTree(ms())
    ans: list[str] = []
    for _ in range(Q):
        q = ms()
        l, r, x = q[0], q[1], q[2]
        ans.append(str(tree.query_range(l, r, x, x + 1)))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
