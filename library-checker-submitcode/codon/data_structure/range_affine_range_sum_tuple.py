# problem: https://judge.yosupo.jp/problem/range_affine_range_sum
# include: algorithm_library/codon/data_structure/TupleSegtree.py
# include: algorithm_library/codon/data_structure/TupleLazySegtree.py


def combine(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    return (left[0] + right[0]) % mod, left[1] + right[1]


def mapping(f: tuple[int, int], value: tuple[int, int]) -> tuple[int, int]:
    a, b = f
    total, length = value
    return (a * total + b * length) % mod, length


def composition(f: tuple[int, int], g: tuple[int, int]) -> tuple[int, int]:
    a, b = f
    c, d = g
    return a * c % mod, (a * d + b) % mod


def main():
    nq = ms()
    Q = nq[1]
    values = [(a, 1) for a in ms()]
    tree = TupleLazySegtree(
        values,
        combine,
        (0, 0),
        mapping,
        composition,
        (1, 0),
        Columns2,
        Columns2,
    )
    ans: list[str] = []
    for _ in range(Q):
        q = ms()
        if q[0] == 0:
            tree.apply(q[1], q[2], (q[3], q[4]))
        else:
            ans.append(str(tree.prod(q[1], q[2])[0]))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
