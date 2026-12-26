# problem: https://judge.yosupo.jp/problem/vertex_add_subtree_sum
# include: algorithm_library/codon/graph/LCA.py
# include: algorithm_library/codon/data_structure/BIT.py


def main():
    nq = ms()
    n, q = nq[0], nq[1]
    values = ms()
    ps = ms()
    edges = [(ps[i], i + 1) for i in range(n - 1)]
    tree = LCA(n, edges)
    bit = BIT([values[v] for v in tree.order])
    ans: list[int] = []
    for _ in range(q):
        query = ms()
        v = query[1]
        if query[0] == 0:
            bit.add(tree.tin[v], query[2])
        else:
            l, r = tree.subtree_range(v)
            ans.append(bit.prod(l, r))
    if ans:
        sys.stdout.write("\n".join(str(x) for x in ans) + "\n")


if __name__ == "__main__":
    main()
