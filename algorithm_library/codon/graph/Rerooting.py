# g[v] の隣接順に merge する。g[v] の要素は (隣接頂点, 辺の情報)。
def rerooting(g, e, merge, add_vertex, add_edge, return_subtrees: Literal[bool] = True):
    """根ごとの答えを求める。merge は結合的で、e は単位元。

    ans[v] は v を根とする木全体の情報。down[v] と up[v] は頂点 0 を根にしたとき、
    v と親の間の辺を除いた v 側、親側の情報。return_subtrees=False では ans を返す。
    """
    n = len(g)
    parent = [-1] * n
    order = [0] if n else []
    i = 0
    while i < len(order):
        v = order[i]
        i += 1
        for u, _ in g[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)

    down = [e] * n
    into_parent = [e] * n
    for v in reversed(order):
        value = e
        for u, _ in g[v]:
            if u != parent[v]:
                value = merge(value, into_parent[u])
        down[v] = add_vertex(value, v)
        if v != 0:
            for u, edge in g[v]:
                if u == parent[v]:
                    into_parent[v] = add_edge(down[v], edge)
                    break

    ans = [e] * n
    up = [e] * n
    from_parent = [e] * n
    for v in order:
        row = g[v]
        degree = len(row)
        suffix = [e] * (degree + 1)
        for j in range(degree - 1, -1, -1):
            u, _ = row[j]
            value = from_parent[v] if u == parent[v] else into_parent[u]
            suffix[j] = merge(value, suffix[j + 1])
        ans[v] = add_vertex(suffix[0], v)
        prefix = e
        for j, (u, edge) in enumerate(row):
            if u == parent[v]:
                value = from_parent[v]
            else:
                value = into_parent[u]
                up[u] = add_vertex(merge(prefix, suffix[j + 1]), v)
                from_parent[u] = add_edge(up[u], edge)
            prefix = merge(prefix, value)

    if return_subtrees:
        return ans, down, up
    return ans
