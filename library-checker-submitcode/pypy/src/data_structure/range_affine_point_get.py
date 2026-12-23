# problem: https://judge.yosupo.jp/problem/range_affine_point_get
# include: algorithm_library/python/data_structure/LazySegtree.py


def main():
    n, q = map(int, readline().split())
    a = list(map(int, readline().split()))

    def combine(left, right):
        return 0

    def mapping(f, x):
        return (f[0] * x + f[1]) % mod

    def composition(f, g):
        return f[0] * g[0] % mod, (f[0] * g[1] + f[1]) % mod

    tree = lazy_segtree(a, combine, 0, mapping, composition, (1, 0))
    ans = []
    for _ in range(q):
        query = list(map(int, readline().split()))
        if query[0] == 0:
            tree.apply(query[1], query[2], (query[3], query[4]))
        else:
            ans.append(str(tree.get(query[1])))
    if ans:
        print("\n".join(ans))


if __name__ == "__main__":
    main()
