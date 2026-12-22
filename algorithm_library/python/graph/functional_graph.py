def functional_graph_cycles(G: list[list[int]]) -> list[list[int]]:
    """各頂点の出次数が 1 の有向グラフの全閉路を O(N) で列挙する。

    G は 0 始まりの隣接リストで、G[v][0] が頂点 v の行き先。
    各閉路は辺の向きに沿った頂点列で、末尾に
    始点を重ねない。自己ループは [v] として返す。
    """
    seen = [-1] * len(G)
    cycles = []
    for start in range(len(G)):
        if seen[start] != -1:
            continue
        v = start
        while seen[v] == -1:
            seen[v] = start
            v = G[v][0]

        # 今回の探索で訪れた頂点に戻ったときだけ、新しい閉路がある。
        if seen[v] == start:
            cycle = [v]
            u = G[v][0]
            while u != v:
                cycle.append(u)
                u = G[u][0]
            cycles.append(cycle)
    return cycles
