# problem: https://judge.yosupo.jp/problem/shortest_path
# include: algorithm_library/python/graph/CSR.py


def main():
    n, m, s, t = map(int, readline().split())
    g = Graph(n, m)
    for _ in range(m):
        u, v, c = map(int, readline().split())
        g.add_edge(u, v, c)

    INF = 10**18
    dist = [INF] * n
    prev = [-1] * n
    dist[s] = 0
    hq = [(0, s)]
    while hq:
        d, u = heappop(hq)
        if d > dist[u]:
            continue
        if u == t:
            break
        for v, c in g.get_edges(u):
            nd = d + c
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heappush(hq, (nd, v))

    if dist[t] == INF:
        print(-1)
        return

    path = []
    cur = t
    while cur != -1:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    out = [f"{dist[t]} {len(path) - 1}"]
    for i in range(len(path) - 1):
        out.append(f"{path[i]} {path[i + 1]}")
    print("\n".join(out))


if __name__ == "__main__":
    main()
