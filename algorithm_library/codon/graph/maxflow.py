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
        self.G = [List[maxflow_edge](2) for _ in range(N + 1)]
        self.N = N
        self.level = [-1] * (N + 1)
        self.it = [0] * (N + 1)

    def add_edge(self, a, b, c):
        self.G[a].append(maxflow_edge(b, c, len(self.G[b]) + int(a == b)))
        self.G[b].append(maxflow_edge(a, 0, len(self.G[a]) - 1))  # 逆向き

    def maxflow(self, start, goal):
        assert start != goal and 0 <= start <= self.N and 0 <= goal <= self.N
        n = self.N + 1
        graph = self.G
        # CSR 形式の連続配列に展開してキャッシュ効率を上げ、最後に残余容量を書き戻す。
        head = Array[int](n + 1)
        head[0] = 0
        for u in range(n):
            head[u + 1] = head[u] + len(graph[u])
        m = head[n]
        to = Array[int](m)
        cap = Array[int](m)
        rev = Array[int](m)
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
        level = self.level.arr
        it = self.it.arr
        que = Array[int](n)
        path = Array[int](n)
        limit = Array[int](n)
        sent = Array[int](n)
        path[0] = goal
        limit[0] = 9223372036854775807

        while True:
            for i in range(n):
                level[i] = -1
            level[start] = 0
            que[0] = start
            front, tail = 0, 1
            # goal の発見時点で、その直前の層まではすべて発見済み。
            while front < tail and level[goal] < 0:
                v = que[front]
                front += 1
                lv = level[v] + 1
                for e in range(head[v], head[v + 1]):
                    if cap[e] > 0:
                        u = to[e]
                        if level[u] < 0:
                            level[u] = lv
                            if u == goal:
                                break
                            que[tail] = u
                            tail += 1
            if level[goal] < 0:
                break

            # goal から層を一つずつ戻り、最短路上で流せる量をまとめて求める。
            for i in range(n):
                it[i] = head[i]
            sp = 0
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
            total_flow += sent[0]

        for u in range(n):
            base = head[u]
            row = graph[u]
            for j in range(len(row)):
                row[j].cap = cap[base + j]
        return total_flow
