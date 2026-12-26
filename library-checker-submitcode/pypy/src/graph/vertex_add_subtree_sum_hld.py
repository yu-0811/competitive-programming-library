# problem: https://judge.yosupo.jp/problem/vertex_add_subtree_sum
# include: algorithm_library/python/graph/LCA.py
# include: algorithm_library/python/data_structure/BIT.py:BIT


def main():
    n, q = map(int, readline().split())
    values = list(map(int, readline().split()))
    edges = ((p, v) for v, p in enumerate(map(int, readline().split()), 1))
    tree = LCA(n, edges)
    bit = BIT([values[v] for v in tree.order])
    ans = []
    for _ in range(q):
        query = list(map(int, readline().split()))
        v = query[1]
        if query[0] == 0:
            bit.add(tree.tin[v], query[2])
        else:
            l, r = tree.subtree_range(v)
            ans.append(bit.prod(l, r))
    if ans:
        sys.stdout.write("\n".join(map(str, ans)) + "\n")


if __name__ == "__main__":
    main()
