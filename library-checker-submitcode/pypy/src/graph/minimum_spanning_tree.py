# problem: https://judge.yosupo.jp/problem/minimum_spanning_tree
# include: algorithm_library/python/graph/UnionFind.py
# include: algorithm_library/python/techniques/TupleSort.py


def main():
    n, m = map(int, readline().split())
    edges = []
    for i in range(m):
        u, v, c = map(int, readline().split())
        edges.append((c, u, v, i))

    uf = UnionFind(n)
    total = 0
    chosen = []
    for c, u, v, idx in tuple_sort(edges, 1):
        if not uf.isSame(u, v):
            uf.union(u, v)
            total += c
            chosen.append(idx)
            if uf.group_count() == 1:
                break

    print(total)
    print(*chosen)


if __name__ == "__main__":
    main()
