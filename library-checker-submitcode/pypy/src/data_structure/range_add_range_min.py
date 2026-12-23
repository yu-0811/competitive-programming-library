# problem: https://judge.yosupo.jp/problem/range_add_range_min
# include: algorithm_library/python/data_structure/LazySegtree.py


def main():
    n, q = map(int, readline().split())
    a = list(map(int, readline().split()))
    INF = 10**18
    tree = lazy_segtree(
        a,
        min,
        INF,
        lambda f, x: x + f,
        lambda f, g: f + g,
        0,
    )
    ans = []
    for _ in range(q):
        query = list(map(int, readline().split()))
        if query[0] == 0:
            tree.apply(query[1], query[2], query[3])
        else:
            ans.append(str(tree.prod(query[1], query[2])))
    if ans:
        print("\n".join(ans))


if __name__ == "__main__":
    main()
