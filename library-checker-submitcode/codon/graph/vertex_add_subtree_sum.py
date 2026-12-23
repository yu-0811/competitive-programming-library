# problem: https://judge.yosupo.jp/problem/vertex_add_subtree_sum
# include: algorithm_library/codon/graph/VertexAddSubtreeSum.py


def main():
    nq = ms()
    n, q = nq[0], nq[1]
    values = ms()
    parents = [-1] + ms()
    tree = VertexAddSubtreeSum(parents, values)
    ans: list[int] = []
    for _ in range(q):
        query = ms()
        if query[0] == 0:
            tree.add(query[1], query[2])
        else:
            ans.append(tree.subtree_sum(query[1]))
    if ans:
        sys.stdout.write("\n".join(str(x) for x in ans) + "\n")


if __name__ == "__main__":
    main()
