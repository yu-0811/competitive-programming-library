# problem: https://judge.yosupo.jp/problem/vertex_add_path_sum
# include: algorithm_library/codon/graph/LCA.py
# include: algorithm_library/codon/data_structure/BIT.py


def main():
    nq = ms()
    n, q = nq[0], nq[1]
    values = ms()
    edges: list[tuple[int, int]] = []
    for _ in range(n - 1):
        uv = ms()
        edges.append((uv[0], uv[1]))
    tree = LCA(n, edges, n - 1)
    bit = BIT([values[v] for v in tree.order])
    ans: list[int] = []
    for _ in range(q):
        query = ms()
        t, u, v = query[0], query[1], query[2]
        if t == 0:
            bit.add(tree.tin[u], v)
        else:
            total = 0
            for l, r in tree.path_segments(u, v):
                total += bit.prod(l, r)
            ans.append(total)
    if ans:
        sys.stdout.write("\n".join(str(x) for x in ans) + "\n")


if __name__ == "__main__":
    main()
