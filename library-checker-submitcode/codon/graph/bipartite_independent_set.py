# problem: https://judge.yosupo.jp/problem/bipartite_independent_set
# include: algorithm_library/codon/graph/hopcroft_karp.py


def main():
    lrm = ms()
    l, r, m = lrm[0], lrm[1], lrm[2]
    g: list[list[int]] = [[] for _ in range(l)]
    for _ in range(m):
        ab = ms()
        g[ab[0]].append(ab[1])

    match_l = hopcroft_karp(g, r)
    match_r = [-1] * r
    for u, v in enumerate(match_l):
        if v >= 0:
            match_r[v] = u

    vis_l = [False] * l
    vis_r = [False] * r
    stack: list[int] = []
    for u in range(l):
        if match_l[u] == -1:
            vis_l[u] = True
            stack.append(u)

    while stack:
        u = stack.pop()
        for v in g[u]:
            if not vis_r[v]:
                vis_r[v] = True
                nu = match_r[v]
                if nu != -1 and not vis_l[nu]:
                    vis_l[nu] = True
                    stack.append(nu)

    ans: list[str] = [str(u) for u in range(l) if vis_l[u]]
    for v in range(r):
        if not vis_r[v]:
            ans.append(str(l + v))
    sys.stdout.write(f"{len(ans)}\n")
    sys.stdout.write(" ".join(ans) + "\n")


if __name__ == "__main__":
    main()
