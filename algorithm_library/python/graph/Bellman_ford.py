inf = pow(10, 18)


def bellman_ford(
    Edges: list[tuple[int, int, int]], N: int, s: int
) -> tuple[list[int], bool]:
    """
    Edges : 有向辺(無向のときは両方入れる)
    N : 頂点数（頂点番号は 0 以上 N 未満）
    s : 始点
    返り値 : (最短距離配列, 始点から到達できる負閉路の有無)
    """
    dist = [inf] * N
    dist[s] = 0
    cnt = 0
    while cnt < N:
        end = True
        for fro, to, cost in Edges:
            if dist[fro] == inf:
                continue
            if dist[to] > dist[fro] + cost:
                dist[to] = dist[fro] + cost
                end = False
        if end:
            break
        cnt += 1

    return dist, cnt == N
