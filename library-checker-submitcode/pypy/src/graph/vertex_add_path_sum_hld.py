# problem: https://judge.yosupo.jp/problem/vertex_add_path_sum
# include: algorithm_library/python/graph/LCA.py
# include: algorithm_library/python/data_structure/BIT.py:BIT


def main():
    n, q = map(int, readline().split())
    values = list(map(int, readline().split()))
    edges = (map(int, readline().split()) for _ in range(n - 1))
    tree = LCA(n, edges, n - 1)
    bit = BIT([values[v] for v in tree.order])
    ans = []
    for _ in range(q):
        t, u, v = map(int, readline().split())
        if t == 0:
            bit.add(tree.tin[u], v)
        else:
            total = 0
            for l, r in tree.path_segments(u, v):
                total += bit.prod(l, r)
            ans.append(total)
    if ans:
        sys.stdout.write("\n".join(map(str, ans)) + "\n")


if __name__ == "__main__":
    main()
