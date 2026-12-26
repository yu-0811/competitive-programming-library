# problem: https://judge.yosupo.jp/problem/vertex_set_path_composite
# include: algorithm_library/python/graph/LCA.py
# include: algorithm_library/python/data_structure/Segtree.py


# 順方向と逆方向で傾きは同じなので、切片だけ両方向を持つ。
def compose(left, right):
    a, b, rev_b = left
    c, d, rev_d = right
    return a * c % mod, (b * c + d) % mod, (rev_d * a + rev_b) % mod


def main():
    n, q = map(int, readline().split())
    functions = []
    for _ in range(n):
        a, b = map(int, readline().split())
        functions.append((a, b, b))
    edges = (map(int, readline().split()) for _ in range(n - 1))
    tree = LCA(n, edges)
    seg = segtree([functions[v] for v in tree.order], compose, (1, 0, 0))
    ans = []
    for _ in range(q):
        t, u, v, x = map(int, readline().split())
        if t == 0:
            seg.set(tree.tin[u], (v, x, x))
        else:
            for l, r in tree.path_segments(u, v, directed=True):
                if l < r:
                    a, b, _ = seg.prod(l, r)
                else:
                    a, _, b = seg.prod(r, l)
                x = (a * x + b) % mod
            ans.append(str(x))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
