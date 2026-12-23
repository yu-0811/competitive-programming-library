# problem: https://judge.yosupo.jp/problem/range_affine_point_get
# include: algorithm_library/codon/data_structure/LazySegtree.py


def combine(left: int, right: int) -> int:
    return 0


def mapping(f: tuple[int, int], x: int) -> int:
    return (f[0] * x + f[1]) % mod


def composition(f: tuple[int, int], g: tuple[int, int]) -> tuple[int, int]:
    return f[0] * g[0] % mod, (f[0] * g[1] + f[1]) % mod


def main():
    nq = ms()
    q = nq[1]
    a = ms()
    tree = lazy_segtree(a, combine, 0, mapping, composition, (1, 0))
    ans: list[str] = []
    for _ in range(q):
        qr = ms()
        if qr[0] == 0:
            tree.apply(qr[1], qr[2], (qr[3], qr[4]))
        else:
            ans.append(str(tree.get(qr[1])))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
