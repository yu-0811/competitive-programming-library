from array import array


# Dinic法 O(V^2 E)
class maxflow_edge:
    __slots__ = ("to", "cap", "rev_idx")

    def __init__(self, to, cap, rev_idx):
        self.to = to  # 行き先
        self.cap = cap  # 容量
        self.rev_idx = rev_idx  # 逆向きの辺のインデックス


class maximum_flow:
    def __init__(self, N):
        self.G = [[] for _ in range(N + 1)]
        self.N = N

    def add_edge(self, a, b, c):
        self.G[a].append(maxflow_edge(b, c, len(self.G[b]) + (a == b)))
        self.G[b].append(maxflow_edge(a, 0, len(self.G[a]) - 1))  # 逆向き

    def maxflow(self, start, goal):
        assert start != goal and 0 <= start <= self.N and 0 <= goal <= self.N
        n = self.N + 1
        graph = self.G
        # CSR 形式の連続配列に展開してキャッシュ効率を上げ、最後に残余容量を書き戻す。
        # 頂点番号と辺番号だけを固定幅にし、容量は Python の整数のまま扱う。
        zero = array("I", [0])
        head = zero * (n + 1)
        for u in range(n):
            head[u + 1] = head[u] + len(graph[u])
        m = head[n]
        to = zero * m
        cap = [0] * m
        rev = zero * m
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
        # 各頂点は BFS に 1 回、終点への各辺も候補に 1 回しか入らない。
        que = zero * n
        targets = zero * len(graph[goal])
        unvisited = array("i", [-1]) * n
        level = self.level = unvisited[:]
        it = head[:]
        path = zero * n
        limit = [0] * n
        sent = [0] * n
        while True:
            # 終点には入らずに BFS。終点へ流せる辺を始点からの距離順に集める。
            level[:] = unvisited
            level[start] = 0
            que[0] = start
            front, tail, count = 0, 1, 0
            while front < tail:
                v = que[front]
                front += 1
                lv = level[v] + 1
                for e in range(head[v], head[v + 1]):
                    if cap[e] > 0:
                        u = to[e]
                        if u == goal:
                            targets[count] = e
                            count += 1
                        elif level[u] < 0:
                            level[u] = lv
                            que[tail] = u
                            tail += 1
            if not count:
                break

            # 最短増加路を塞いだ後も、同じ層を使って通れる長い経路に流す。
            # 終点以外では必ず 1 層ずつ戻るため、逆辺はこの回の探索に影響しない。
            it[:] = head
            for i in range(count):
                last = targets[i]
                v = to[rev[last]]
                if level[v] < 0:
                    continue
                sp = 0
                path[0] = v
                limit[0] = cap[last]
                sent[0] = 0
                while sp >= 0:
                    v = path[sp]
                    rem = limit[sp] - sent[sp]
                    if v == start:
                        sent[sp] = limit[sp]
                    elif rem:
                        e, end = it[v], head[v + 1]
                        lv = level[v] - 1
                        while e < end and (level[to[e]] != lv or cap[rev[e]] <= 0):
                            e += 1
                        it[v] = e
                        if e < end:
                            sp += 1
                            path[sp] = to[e]
                            limit[sp] = min(rem, cap[rev[e]])
                            sent[sp] = 0
                            continue
                        # これ以上流せない頂点はこのフェーズの探索対象から外す。
                        level[v] = -1

                    pushed = sent[sp]
                    sp -= 1
                    if sp >= 0:
                        parent = path[sp]
                        e = it[parent]
                        if pushed:
                            cap[rev[e]] -= pushed
                            cap[e] += pushed
                            sent[sp] += pushed
                        if level[v] < 0 or cap[rev[e]] == 0:
                            it[parent] = e + 1
                if sent[0]:
                    cap[last] -= sent[0]
                    cap[rev[last]] += sent[0]
                    total_flow += sent[0]

        for u in range(n):
            base = head[u]
            row = graph[u]
            for j in range(len(row)):
                row[j].cap = cap[base + j]
        self.it = [0] * n
        return total_flow

    # 既存の層と隣接リスト上の探索位置を使い、増加路を 1 本だけ探す場合。
    def dfs(self, v, goal, f):
        graph, level, it = self.G, self.level, self.it
        vertices = [v]
        path = []
        limits = [f]
        while vertices:
            v = vertices[-1]
            if v == goal:
                flow = limits[-1]
                for edge in path:
                    edge.cap -= flow
                    graph[edge.to][edge.rev_idx].cap += flow
                return flow

            row = graph[v]
            i = it[v]
            while i < len(row):
                edge = row[i]
                if edge.cap > 0 and level[edge.to] == level[v] + 1:
                    it[v] = i
                    vertices.append(edge.to)
                    path.append(edge)
                    limits.append(min(limits[-1], edge.cap))
                    break
                i += 1
            else:
                it[v] = i
                level[v] = -1  # この頂点からはこれ以上流せない
                vertices.pop()
                limits.pop()
                if path:
                    path.pop()
                    it[vertices[-1]] += 1
        return 0
