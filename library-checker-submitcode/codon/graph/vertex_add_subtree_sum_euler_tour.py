# problem: https://judge.yosupo.jp/problem/vertex_add_subtree_sum
# include: algorithm_library/codon/graph/EulerTourOrder.py
# include: algorithm_library/codon/data_structure/BIT.py


def main():
    nq = ms()
    n, q = nq[0], nq[1]
    values = ms()
    G: list[list[int]] = [[] for _ in range(n)]
    # 番号を反転し、親番号の大小や根が 0 であることに依存せず使う。
    ps = ms()
    for i in range(n - 1):
        u, v = n - 1 - ps[i], n - 1 - (i + 1)
        G[u].append(v)
        G[v].append(u)
    tin, tout, order = euler_tour(G, n - 1)
    bit = BIT([values[n - 1 - v] for v in order])
    ans: list[int] = []
    for _ in range(q):
        query = ms()
        v = n - 1 - query[1]
        if query[0] == 0:
            bit.add(tin[v], query[2])
        else:
            ans.append(bit.prod(tin[v], tout[v]))
    if ans:
        sys.stdout.write("\n".join(str(x) for x in ans) + "\n")


if __name__ == "__main__":
    main()
