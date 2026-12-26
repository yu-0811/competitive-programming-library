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
                # 残余容量が 0 の辺は行き先 v を ~v と記録し、BFS は to だけを走査する。
                to[idx] = edge.to if edge.cap > 0 else ~edge.to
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
        targets = Array[int](len(graph[goal]))

        while True:
            # 終点には入らずに BFS。終点へ流せる辺を始点からの距離順に集める。
            for i in range(n):
                level[i] = -1
            level[start] = 0
            que[0] = start
            front, tail, count = 0, 1, 0
            while front < tail:
                v = que[front]
                front += 1
                lv = level[v] + 1
                for e in range(head[v], head[v + 1]):
                    u = to[e]
                    if u >= 0 and level[u] < 0:
                        if u == goal:
                            targets[count] = e
                            count += 1
                        else:
                            level[u] = lv
                            que[tail] = u
                            tail += 1
            if not count:
                break

            # 最短増加路を塞いだ後も、同じ層を使って通れる長い経路に流す。
            # 終点以外では必ず 1 層ずつ戻るため、逆辺はこの回の探索に影響しない。
            for i in range(n):
                it[i] = head[i]
            sent[0] = 0
            for i in range(count):
                # 終点からの最初の 1 辺だけを指定し、以降は層に沿って逆向きに DFS。
                last = targets[i]
                e = rev[last]
                u = to[e]
                v = u if u >= 0 else ~u
                if level[v] < 0:
                    continue
                it[goal] = e
                sp = 1
                path[1] = v
                limit[1] = cap[last]
                sent[1] = 0
                while sp:
                    v = path[sp]
                    rem = limit[sp] - sent[sp]
                    if v == start:
                        sent[sp] = limit[sp]
                    elif rem:
                        e, end = it[v], head[v + 1]
                        lv = level[v] - 1
                        while e < end:
                            u = to[e]
                            u = u if u >= 0 else ~u
                            if level[u] == lv and to[rev[e]] >= 0:
                                break
                            e += 1
                        it[v] = e
                        if e < end:
                            sp += 1
                            path[sp] = u
                            limit[sp] = min(rem, cap[rev[e]])
                            sent[sp] = 0
                            continue
                        # これ以上流せない頂点はこのフェーズの探索対象から外す。
                        level[v] = -1

                    pushed = sent[sp]
                    sp -= 1
                    parent = path[sp]
                    e = it[parent]
                    r = rev[e]
                    if pushed:
                        # v → parent に流す。容量の変化に合わせて両辺の符号も更新する。
                        cap[r] -= pushed
                        cap[e] += pushed
                        to[e] = v
                        if cap[r] == 0:
                            to[r] = ~parent
                        sent[sp] += pushed
                    if level[v] < 0 or cap[r] == 0:
                        it[parent] = e + 1
            total_flow += sent[0]

        for u in range(n):
            base = head[u]
            row = graph[u]
            for j in range(len(row)):
                row[j].cap = cap[base + j]
        return total_flow
