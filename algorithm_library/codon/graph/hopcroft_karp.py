def hopcroft_karp(g, m):
    # g[u] は左頂点 u の隣接先。右頂点は 0 以上 m 未満。
    # 左頂点ごとの相手を返す。未マッチは -1。O((V+E)√V)
    n = len(g)
    left = [-1] * n
    right = [-1] * m
    head = [0] * (m + 1)
    start = Array[int](n + 1)
    start[0] = 0
    # 長さ 1 の増加路は最初の走査でまとめて処理する。
    free = 0
    for u, row in enumerate(g):
        start[u + 1] = start[u] + len(row)
        for v in row:
            head[v] += 1
            if left[u] < 0 and right[v] < 0:
                left[u] = v
                right[v] = u
        if row and left[u] < 0:
            free += 1
    if not free:
        return left
    for v in range(m):
        head[v + 1] += head[v]
    # 順方向、逆方向とも CSR 形式で保持する。
    to = Array[int](head[m])
    rev = Array[int](head[m])
    for u, row in enumerate(g):
        for j, v in enumerate(row):
            to[start[u] + j] = v
            head[v] -= 1
            rev[head[v]] = u

    src = [v for v in range(m) if right[v] < 0 and head[v] < head[v + 1]]
    dist = Array[int](n)
    que = Array[int](m)
    starts = Array[int](free)
    path = Array[int](n)
    it = Array[int](n)
    while free and src:
        # 空いている右頂点から逆向き BFS。増加路の始点が距離順に並ぶ。
        for u in range(n):
            dist[u] = -1
        for i, v in enumerate(src):
            que[i] = v
        front, tail = 0, len(src)
        size = d = 0
        while front < tail:
            end = tail
            while front < end:
                v = que[front]
                front += 1
                for e in range(head[v], head[v + 1]):
                    u = rev[e]
                    if dist[u] < 0:
                        dist[u] = d
                        w = left[u]
                        if w < 0:
                            starts[size] = u
                            size += 1
                        else:
                            que[tail] = w
                            tail += 1
            d += 1
        if not size:
            break

        # まず最短増加路を極大に選び、残った頂点でより長い経路も探す。
        for i in range(size):
            s = starts[i]
            path[0] = s
            it[s] = start[s]
            sp = 0
            while sp >= 0:
                u = path[sp]
                for j in range(it[u], start[u + 1]):
                    v = to[j]
                    w = right[v]
                    if w < 0:
                        if dist[u] == 0:
                            for k in range(sp, -1, -1):
                                x = path[k]
                                dist[x] = -1
                                right[v] = x
                                left[x], v = v, left[x]
                            free -= 1
                            sp = -1
                            break
                    elif dist[u] > 0 and dist[w] == dist[u] - 1:
                        it[u] = j + 1
                        sp += 1
                        path[sp] = w
                        it[w] = start[w]
                        break
                else:
                    dist[u] = -1
                    sp -= 1
        src = [v for v in src if right[v] < 0]
    return left
