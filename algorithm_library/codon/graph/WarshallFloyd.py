# 無向グラフ、1-index


def WarshallFloyd(N: int, G: list[list[tuple[int, int]]], inf: int = 10**18):
    dist = [[inf] * (N + 1) for _ in range(N + 1)]
    for i in range(N + 1):
        dist[i][i] = 0
    for i in range(1, N + 1):
        for j, c in G[i]:
            if dist[i][j] > c:
                dist[i][j] = c
            if dist[j][i] > c:
                dist[j][i] = c

    for k in range(1, N + 1):
        for i in range(1, N + 1):
            if dist[i][k] == inf:
                continue
            for j in range(1, N + 1):
                if dist[k][j] == inf:
                    continue
                if dist[i][j] > dist[i][k] + dist[k][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist
