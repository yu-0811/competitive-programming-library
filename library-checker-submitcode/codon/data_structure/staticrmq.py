# problem: https://judge.yosupo.jp/problem/staticrmq
# include: algorithm_library/codon/data_structure/SparseTable.py


def op(a: int, b: int) -> int:
    return a if a < b else b


def main():
    nq = ms()
    Q = nq[1]
    table = SparseTable(ms(), op)
    ans: list[str] = []
    for _ in range(Q):
        q = ms()
        ans.append(str(table.query(q[0], q[1])))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
