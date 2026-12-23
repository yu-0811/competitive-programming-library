# problem: https://judge.yosupo.jp/problem/lca
# include: algorithm_library/codon/graph/EulerTour.py


def main():
    nq = ms()
    N, Q = nq[0], nq[1]
    tree = EulerTour(N)
    ps = ms()
    for i in range(N - 1):
        tree.add_edge(ps[i], i + 1, 1)
    tree.build(0, path_sum=False)
    ans = [0] * Q
    for i in range(Q):
        uv = ms()
        ans[i] = tree.lca(uv[0], uv[1])
    if ans:
        sys.stdout.write("\n".join(str(x) for x in ans) + "\n")


if __name__ == "__main__":
    main()
