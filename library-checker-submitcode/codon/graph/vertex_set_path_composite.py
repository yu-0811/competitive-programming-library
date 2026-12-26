# problem: https://judge.yosupo.jp/problem/vertex_set_path_composite
# include: algorithm_library/codon/graph/LCA.py
# include: algorithm_library/codon/data_structure/Segtree.py


# 順方向と逆方向で傾きは同じなので、切片だけ両方向を持つ。
def compose(left: tuple[int, int, int], right: tuple[int, int, int]) -> tuple[int, int, int]:
    a, b, rev_b = left
    c, d, rev_d = right
    return a * c % mod, (b * c + d) % mod, (rev_d * a + rev_b) % mod


def main():
    nq = ms()
    n, q = nq[0], nq[1]
    functions: list[tuple[int, int, int]] = []
    for _ in range(n):
        ab = ms()
        functions.append((ab[0], ab[1], ab[1]))
    edges: list[tuple[int, int]] = []
    for _ in range(n - 1):
        uv = ms()
        edges.append((uv[0], uv[1]))
    tree = LCA(n, edges)
    seg = segtree([functions[v] for v in tree.order], compose, (1, 0, 0))
    ans: list[str] = []
    for _ in range(q):
        query = ms()
        t, u, v, x = query[0], query[1], query[2], query[3]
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
