# problem: https://judge.yosupo.jp/problem/jump_on_tree
# include: algorithm_library/codon/graph/LCA.py


def main():
    nq = ms()
    N, Q = nq[0], nq[1]
    edges: list[tuple[int, int]] = []
    for _ in range(N - 1):
        uv = ms()
        edges.append((uv[0], uv[1]))
    tree = LCA(N, edges)
    ans: list[str] = []
    for _ in range(Q):
        uvk = ms()
        u, v, k = uvk[0], uvk[1], uvk[2]
        ans.append(str(tree.jump(u, v, k)))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
