# n: 変数数
# clause: 要素 (i, f, j, g) は (x[i] == f) or (x[j] == g) 0-indexed
# 満たすT/Fの組があればそれを、なければNoneを返す
def two_sat(n: int, clause):
    N = 2 * n
    s = [0] * (N + 1)
    # 節を 2 回走査し、含意グラフを CSR に直接書き込む。
    clauses = clause if isinstance(clause, list) else list(clause)
    for i, f, j, g in clauses:
        s[2 * i + (not f)] += 1
        s[2 * j + (not g)] += 1
    for i in range(N):
        s[i + 1] += s[i]
    to = Array[int](s[N])
    for i, f, j, g in clauses:
        a, b = 2 * i + (not f), 2 * j + (not g)
        s[a] -= 1
        to[s[a]] = b ^ 1
        s[b] -= 1
        to[s[b]] = a ^ 1
    d = [-1] * N  # 未訪問: -1、探索中: S 内の位置、確定済み: N 以上
    S, P = List[int](N), List[int](N)  # S: 未確定の頂点、P: 成分の根候補の位置
    st = List[int](N)
    k = N
    for r in range(N):
        if d[r] != -1:
            continue
        if s[r] == s[r + 1]:
            d[r] = k
            k += 1
            continue
        st.append(r)
        while st:
            v = st.pop()
            if v < 0:  # ~v は帰りがけ
                if P[-1] == d[~v]:
                    b = P.pop()
                    while len(S) > b:
                        u = S.pop()
                        d[u] = k
                        if d[u ^ 1] == k:
                            return None
                    k += 1
            elif d[v] == -1:
                d[v] = len(S)
                S.append(v)
                P.append(d[v])
                st.append(~v)
                # 隣接リストのスライスを作らず、確定済みの成分は飛ばす。
                for i in range(s[v], s[v + 1]):
                    u = to[i]
                    if d[u] < N:
                        st.append(u)
            else:
                while P[-1] > d[v]:
                    P.pop()
    return [d[2 * i] > d[2 * i + 1] for i in range(n)]
