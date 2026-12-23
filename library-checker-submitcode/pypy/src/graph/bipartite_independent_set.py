# problem: https://judge.yosupo.jp/problem/bipartite_independent_set
# include: algorithm_library/python/graph/hopcroft_karp.py


def main():
    l, r, m = map(int, readline().split())
    g = [[] for _ in range(l)]
    for _ in range(m):
        a, b = map(int, readline().split())
        g[a].append(b)

    match_l = hopcroft_karp(g, r)
    match_r = [-1] * r
    for u, v in enumerate(match_l):
        if v >= 0:
            match_r[v] = u

    vis_l = [False] * l
    vis_r = [False] * r
    stack = []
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

    ans = [u for u in range(l) if vis_l[u]] + [l + v for v in range(r) if not vis_r[v]]
    print(len(ans))
    print(*ans)


if __name__ == "__main__":
    main()
