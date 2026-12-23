# problem: https://judge.yosupo.jp/problem/range_add_range_min
# include: algorithm_library/codon/data_structure/LazySegtree.py


def combine(a: int, b: int) -> int:
    return a if a < b else b


def mapping(f: int, x: int) -> int:
    return x + f


def composition(f: int, g: int) -> int:
    return f + g


def main():
    nq = ms()
    q = nq[1]
    a = ms()
    INF = 10**18
    tree = lazy_segtree(a, combine, INF, mapping, composition, 0)
    ans: list[str] = []
    for _ in range(q):
        qr = ms()
        if qr[0] == 0:
            tree.apply(qr[1], qr[2], qr[3])
        else:
            ans.append(str(tree.prod(qr[1], qr[2])))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
