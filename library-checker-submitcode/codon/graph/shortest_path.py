# problem: https://judge.yosupo.jp/problem/shortest_path
# include: algorithm_library/codon/graph/CSR.py
from heapq import heappop, heappush


def main():
    nmst = ms()
    n, m, s, t = nmst[0], nmst[1], nmst[2], nmst[3]
    g = Graph(n, m)
    for _ in range(m):
        e = ms()
        g.add_edge(e[0], e[1], e[2])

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
        sys.stdout.write("-1\n")
        return

    path: list[int] = []
    cur = t
    while cur != -1:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    out: list[str] = [f"{dist[t]} {len(path) - 1}"]
    for i in range(len(path) - 1):
        out.append(f"{path[i]} {path[i + 1]}")
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
