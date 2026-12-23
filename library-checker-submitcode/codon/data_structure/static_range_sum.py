# problem: https://judge.yosupo.jp/problem/static_range_sum
# include: algorithm_library/codon/data_structure/DisjointSparseTable.py


def add(a: int, b: int) -> int:
    return a + b


def main():
    nq = ms()
    Q = nq[1]
    table = DisjointSparseTable(ms(), add)
    ans: list[str] = []
    for _ in range(Q):
        q = ms()
        l, r = q[0], q[1]
        ans.append(str(table.query(l, r) if l < r else 0))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
