# problem: https://judge.yosupo.jp/problem/point_set_range_composite
# include: algorithm_library/codon/data_structure/Segtree.py


def compose(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    a, b = left
    c, d = right
    return a * c % mod, (b * c + d) % mod


def main():
    nq = ms()
    N, Q = nq[0], nq[1]
    functions: list[tuple[int, int]] = []
    for _ in range(N):
        ab = ms()
        functions.append((ab[0], ab[1]))
    tree = segtree(functions, compose, (1, 0))
    ans: list[str] = []
    for _ in range(Q):
        q = ms()
        if q[0] == 0:
            tree.set(q[1], (q[2], q[3]))
        else:
            l, r, x = q[1], q[2], q[3]
            a, b = tree.prod(l, r) if l < r else (1, 0)
            ans.append(str((a * x + b) % mod))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
