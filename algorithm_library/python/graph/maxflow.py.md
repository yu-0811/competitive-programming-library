---
data:
  _extendedDependsOn: []
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: py
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "from array import array\n\n\n# Dinic\u6CD5 O(V^2 E)\nclass maxflow_edge:\n\
    \    __slots__ = (\"to\", \"cap\", \"rev_idx\")\n\n    def __init__(self, to,\
    \ cap, rev_idx):\n        self.to = to  # \u884C\u304D\u5148\n        self.cap\
    \ = cap  # \u5BB9\u91CF\n        self.rev_idx = rev_idx  # \u9006\u5411\u304D\u306E\
    \u8FBA\u306E\u30A4\u30F3\u30C7\u30C3\u30AF\u30B9\n\n\nclass maximum_flow:\n  \
    \  def __init__(self, N):\n        self.G = [[] for _ in range(N + 1)]\n     \
    \   self.N = N\n\n    def add_edge(self, a, b, c):\n        self.G[a].append(maxflow_edge(b,\
    \ c, len(self.G[b]) + (a == b)))\n        self.G[b].append(maxflow_edge(a, 0,\
    \ len(self.G[a]) - 1))  # \u9006\u5411\u304D\n\n    def maxflow(self, start, goal):\n\
    \        assert start != goal and 0 <= start <= self.N and 0 <= goal <= self.N\n\
    \        n = self.N + 1\n        graph = self.G\n        # CSR \u5F62\u5F0F\u306E\
    \u9023\u7D9A\u914D\u5217\u306B\u5C55\u958B\u3057\u3066\u30AD\u30E3\u30C3\u30B7\
    \u30E5\u52B9\u7387\u3092\u4E0A\u3052\u3001\u6700\u5F8C\u306B\u6B8B\u4F59\u5BB9\
    \u91CF\u3092\u66F8\u304D\u623B\u3059\u3002\n        # \u9802\u70B9\u756A\u53F7\
    \u3068\u8FBA\u756A\u53F7\u3060\u3051\u3092\u56FA\u5B9A\u5E45\u306B\u3057\u3001\
    \u5BB9\u91CF\u306F Python \u306E\u6574\u6570\u306E\u307E\u307E\u6271\u3046\u3002\
    \n        zero = array(\"I\", [0])\n        head = zero * (n + 1)\n        for\
    \ u in range(n):\n            head[u + 1] = head[u] + len(graph[u])\n        m\
    \ = head[n]\n        to = zero * m\n        cap = [0] * m\n        rev = zero\
    \ * m\n        for u in range(n):\n            base = head[u]\n            row\
    \ = graph[u]\n            for j in range(len(row)):\n                edge = row[j]\n\
    \                idx = base + j\n                to[idx] = edge.to\n         \
    \       cap[idx] = edge.cap\n                rev[idx] = head[edge.to] + edge.rev_idx\n\
    \n        total_flow = 0\n        # \u5404\u9802\u70B9\u306F BFS \u306B 1 \u56DE\
    \u3001\u7D42\u70B9\u3078\u306E\u5404\u8FBA\u3082\u5019\u88DC\u306B 1 \u56DE\u3057\
    \u304B\u5165\u3089\u306A\u3044\u3002\n        que = zero * n\n        targets\
    \ = zero * len(graph[goal])\n        unvisited = array(\"i\", [-1]) * n\n    \
    \    level = self.level = unvisited[:]\n        it = head[:]\n        path = zero\
    \ * n\n        limit = [0] * n\n        sent = [0] * n\n        while True:\n\
    \            # \u7D42\u70B9\u306B\u306F\u5165\u3089\u305A\u306B BFS\u3002\u7D42\
    \u70B9\u3078\u6D41\u305B\u308B\u8FBA\u3092\u59CB\u70B9\u304B\u3089\u306E\u8DDD\
    \u96E2\u9806\u306B\u96C6\u3081\u308B\u3002\n            level[:] = unvisited\n\
    \            level[start] = 0\n            que[0] = start\n            front,\
    \ tail, count = 0, 1, 0\n            while front < tail:\n                v =\
    \ que[front]\n                front += 1\n                lv = level[v] + 1\n\
    \                for e in range(head[v], head[v + 1]):\n                    if\
    \ cap[e] > 0:\n                        u = to[e]\n                        if u\
    \ == goal:\n                            targets[count] = e\n                 \
    \           count += 1\n                        elif level[u] < 0:\n         \
    \                   level[u] = lv\n                            que[tail] = u\n\
    \                            tail += 1\n            if not count:\n          \
    \      break\n\n            # \u6700\u77ED\u5897\u52A0\u8DEF\u3092\u585E\u3044\
    \u3060\u5F8C\u3082\u3001\u540C\u3058\u5C64\u3092\u4F7F\u3063\u3066\u901A\u308C\
    \u308B\u9577\u3044\u7D4C\u8DEF\u306B\u6D41\u3059\u3002\n            # \u7D42\u70B9\
    \u4EE5\u5916\u3067\u306F\u5FC5\u305A 1 \u5C64\u305A\u3064\u623B\u308B\u305F\u3081\
    \u3001\u9006\u8FBA\u306F\u3053\u306E\u56DE\u306E\u63A2\u7D22\u306B\u5F71\u97FF\
    \u3057\u306A\u3044\u3002\n            it[:] = head\n            for i in range(count):\n\
    \                last = targets[i]\n                v = to[rev[last]]\n      \
    \          if level[v] < 0:\n                    continue\n                sp\
    \ = 0\n                path[0] = v\n                limit[0] = cap[last]\n   \
    \             sent[0] = 0\n                while sp >= 0:\n                  \
    \  v = path[sp]\n                    rem = limit[sp] - sent[sp]\n            \
    \        if v == start:\n                        sent[sp] = limit[sp]\n      \
    \              elif rem:\n                        e, end = it[v], head[v + 1]\n\
    \                        lv = level[v] - 1\n                        while e <\
    \ end and (level[to[e]] != lv or cap[rev[e]] <= 0):\n                        \
    \    e += 1\n                        it[v] = e\n                        if e <\
    \ end:\n                            sp += 1\n                            path[sp]\
    \ = to[e]\n                            limit[sp] = min(rem, cap[rev[e]])\n   \
    \                         sent[sp] = 0\n                            continue\n\
    \                        # \u3053\u308C\u4EE5\u4E0A\u6D41\u305B\u306A\u3044\u9802\
    \u70B9\u306F\u3053\u306E\u30D5\u30A7\u30FC\u30BA\u306E\u63A2\u7D22\u5BFE\u8C61\
    \u304B\u3089\u5916\u3059\u3002\n                        level[v] = -1\n\n    \
    \                pushed = sent[sp]\n                    sp -= 1\n            \
    \        if sp >= 0:\n                        parent = path[sp]\n            \
    \            e = it[parent]\n                        if pushed:\n            \
    \                cap[rev[e]] -= pushed\n                            cap[e] +=\
    \ pushed\n                            sent[sp] += pushed\n                   \
    \     if level[v] < 0 or cap[rev[e]] == 0:\n                            it[parent]\
    \ = e + 1\n                if sent[0]:\n                    cap[last] -= sent[0]\n\
    \                    cap[rev[last]] += sent[0]\n                    total_flow\
    \ += sent[0]\n\n        for u in range(n):\n            base = head[u]\n     \
    \       row = graph[u]\n            for j in range(len(row)):\n              \
    \  row[j].cap = cap[base + j]\n        self.it = [0] * n\n        return total_flow\n\
    \n    # \u65E2\u5B58\u306E\u5C64\u3068\u96A3\u63A5\u30EA\u30B9\u30C8\u4E0A\u306E\
    \u63A2\u7D22\u4F4D\u7F6E\u3092\u4F7F\u3044\u3001\u5897\u52A0\u8DEF\u3092 1 \u672C\
    \u3060\u3051\u63A2\u3059\u5834\u5408\u3002\n    def dfs(self, v, goal, f):\n \
    \       graph, level, it = self.G, self.level, self.it\n        vertices = [v]\n\
    \        path = []\n        limits = [f]\n        while vertices:\n          \
    \  v = vertices[-1]\n            if v == goal:\n                flow = limits[-1]\n\
    \                for edge in path:\n                    edge.cap -= flow\n   \
    \                 graph[edge.to][edge.rev_idx].cap += flow\n                return\
    \ flow\n\n            row = graph[v]\n            i = it[v]\n            while\
    \ i < len(row):\n                edge = row[i]\n                if edge.cap >\
    \ 0 and level[edge.to] == level[v] + 1:\n                    it[v] = i\n     \
    \               vertices.append(edge.to)\n                    path.append(edge)\n\
    \                    limits.append(min(limits[-1], edge.cap))\n              \
    \      break\n                i += 1\n            else:\n                it[v]\
    \ = i\n                level[v] = -1  # \u3053\u306E\u9802\u70B9\u304B\u3089\u306F\
    \u3053\u308C\u4EE5\u4E0A\u6D41\u305B\u306A\u3044\n                vertices.pop()\n\
    \                limits.pop()\n                if path:\n                    path.pop()\n\
    \                    it[vertices[-1]] += 1\n        return 0\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/python/graph/maxflow.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/graph/maxflow.py
layout: document
redirect_from:
- /library/algorithm_library/python/graph/maxflow.py
- /library/algorithm_library/python/graph/maxflow.py.html
title: algorithm_library/python/graph/maxflow.py
---
