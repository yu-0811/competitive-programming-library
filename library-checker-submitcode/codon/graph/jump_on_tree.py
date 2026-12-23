# problem: https://judge.yosupo.jp/problem/jump_on_tree
# include: algorithm_library/codon/graph/LCA.py
# include: algorithm_library/codon/techniques/Doubling.py


def main():
    nq = ms()
    N, Q = nq[0], nq[1]
    edges: list[tuple[int, int]] = []
    for _ in range(N - 1):
        uv = ms()
        edges.append((uv[0], uv[1]))
    tree = LCA(N, edges)
    # Build the jump table through Doubling.py as well as testing LCA.py.
    nxt = [max(0, parent) for parent in tree.par[:N]]
    dp = doubling(nxt, N - 1)
    ans: list[str] = []
    for _ in range(Q):
        uvk = ms()
        u, v, k = uvk[0], uvk[1], uvk[2]
        ancestor = tree.lca(u, v)
        up = tree.dep[u] - tree.dep[ancestor]
        distance = up + tree.dep[v] - tree.dep[ancestor]
        if k > distance:
            ans.append("-1")
        elif k <= up:
            ans.append(str(query(dp, u, k)))
        else:
            ans.append(str(query(dp, v, distance - k)))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
