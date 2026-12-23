# problem: https://judge.yosupo.jp/problem/point_add_range_sum
# include: algorithm_library/codon/data_structure/Segtree.py


def add_op(a: int, b: int) -> int:
    return a + b


def main():
    nq = ms()
    Q = nq[1]
    tree = segtree(ms(), add_op, 0)
    ans: list[str] = []
    for _ in range(Q):
        q = ms()
        t, x, y = q[0], q[1], q[2]
        if t == 0:
            tree.add(x, y)
        else:
            ans.append(str(tree.prod(x, y) if x < y else 0))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
