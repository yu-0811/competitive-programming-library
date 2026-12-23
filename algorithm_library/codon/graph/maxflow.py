# Dinic法 O(V^2 E)
class maxflow_edge:
    to: int
    cap: int
    rev_idx: int

    def __init__(self, to: int, cap: int, rev_idx: int):
        self.to = to  # 行き先
        self.cap = cap  # 容量
        self.rev_idx = rev_idx  # 逆向きの辺のインデックス


class maximum_flow:
    def __init__(self, N):
        self.G: list[list[maxflow_edge]] = [[] for _ in range(N + 1)]
        self.N = N
        self.level = [-1] * (N + 1)
        self.it = [0] * (N + 1)

    def add_edge(self, a, b, c):
        self.G[a].append(maxflow_edge(b, c, len(self.G[b]) + int(a == b)))
        self.G[b].append(maxflow_edge(a, 0, len(self.G[a]) - 1))  # 逆向き

    def maxflow(self, start, goal):
        assert start != goal
        n = self.N + 1
        graph = self.G
        # CSR 形式の連続配列に展開してキャッシュ効率を上げ、最後に残余容量を書き戻す。
        head = [0] * (n + 1)
        for u in range(n):
            head[u + 1] = head[u] + len(graph[u])
        m = head[n]
        to = [0] * m
        cap = [0] * m
        rev = [0] * m
        for u in range(n):
            base = head[u]
            row = graph[u]
            for j in range(len(row)):
                edge = row[j]
                idx = base + j
                to[idx] = edge.to
                cap[idx] = edge.cap
                rev[idx] = head[edge.to] + edge.rev_idx

        total_flow = 0
        flow_limit = 9223372036854775807
        level = self.level
        it = self.it
        que = [0] * n
        st_v = [0] * (n + 1)
        st_e = [0] * (n + 1)
        st_lim = [0] * (n + 1)
        st_pushed = [0] * (n + 1)

        while True:
            for i in range(n):
                level[i] = -1
            level[start] = 0
            que[0] = start
            qh = 0
            qt = 1
            while qh < qt:
                v = que[qh]
                qh += 1
                if v == goal:
                    break
                lv = level[v] + 1
                for e in range(head[v], head[v + 1]):
                    if cap[e] > 0:
                        u = to[e]
                        if level[u] == -1:
                            level[u] = lv
                            que[qt] = u
                            qt += 1
            if level[goal] == -1:
                break

            for i in range(n):
                it[i] = head[i]

            # 非再帰でブロッキングフローをまとめて流す。
            sp = 0
            st_v[0] = start
            st_lim[0] = flow_limit
            st_pushed[0] = 0
            while sp >= 0:
                v = st_v[sp]
                rem = st_lim[sp] - st_pushed[sp]
                if v == goal:
                    pushed = st_lim[sp]
                    sp -= 1
                    e = st_e[sp]
                    cap[e] -= pushed
                    cap[rev[e]] += pushed
                    st_pushed[sp] += pushed
                    if cap[e] == 0:
                        it[st_v[sp]] = e + 1
                    continue
                if rem == 0:
                    pushed = st_pushed[sp]
                    sp -= 1
                    if sp >= 0:
                        e = st_e[sp]
                        cap[e] -= pushed
                        cap[rev[e]] += pushed
                        st_pushed[sp] += pushed
                        if cap[e] == 0:
                            it[st_v[sp]] = e + 1
                    continue
                e = it[v]
                end_e = head[v + 1]
                lv = level[v] + 1
                found = False
                while e < end_e:
                    if cap[e] > 0 and level[to[e]] == lv:
                        it[v] = e
                        st_e[sp] = e
                        sp += 1
                        st_v[sp] = to[e]
                        st_lim[sp] = rem if rem < cap[e] else cap[e]
                        st_pushed[sp] = 0
                        found = True
                        break
                    e += 1
                if not found:
                    it[v] = end_e
                    level[v] = -1
                    pushed = st_pushed[sp]
                    sp -= 1
                    if sp >= 0:
                        e = st_e[sp]
                        if pushed > 0:
                            cap[e] -= pushed
                            cap[rev[e]] += pushed
                            st_pushed[sp] += pushed
                        it[st_v[sp]] = e + 1
            total_flow += st_pushed[0]

        for u in range(n):
            base = head[u]
            row = graph[u]
            for j in range(len(row)):
                row[j].cap = cap[base + j]
        return total_flow
