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
  code: "# Dinic\u6CD5 O(V^2 E)\nclass maxflow_edge:\n    to: int\n    cap: int\n\
    \    rev_idx: int\n\n    def __init__(self, to: int, cap: int, rev_idx: int):\n\
    \        self.to = to  # \u884C\u304D\u5148\n        self.cap = cap  # \u5BB9\u91CF\
    \n        self.rev_idx = rev_idx  # \u9006\u5411\u304D\u306E\u8FBA\u306E\u30A4\
    \u30F3\u30C7\u30C3\u30AF\u30B9\n\n\nclass maximum_flow:\n    def __init__(self,\
    \ N):\n        self.G = [List[maxflow_edge](2) for _ in range(N + 1)]\n      \
    \  self.N = N\n        self.level = [-1] * (N + 1)\n        self.it = [0] * (N\
    \ + 1)\n\n    def add_edge(self, a, b, c):\n        self.G[a].append(maxflow_edge(b,\
    \ c, len(self.G[b]) + int(a == b)))\n        self.G[b].append(maxflow_edge(a,\
    \ 0, len(self.G[a]) - 1))  # \u9006\u5411\u304D\n\n    def maxflow(self, start,\
    \ goal):\n        assert start != goal and 0 <= start <= self.N and 0 <= goal\
    \ <= self.N\n        n = self.N + 1\n        graph = self.G\n        # CSR \u5F62\
    \u5F0F\u306E\u9023\u7D9A\u914D\u5217\u306B\u5C55\u958B\u3057\u3066\u30AD\u30E3\
    \u30C3\u30B7\u30E5\u52B9\u7387\u3092\u4E0A\u3052\u3001\u6700\u5F8C\u306B\u6B8B\
    \u4F59\u5BB9\u91CF\u3092\u66F8\u304D\u623B\u3059\u3002\n        head = Array[int](n\
    \ + 1)\n        head[0] = 0\n        for u in range(n):\n            head[u +\
    \ 1] = head[u] + len(graph[u])\n        m = head[n]\n        to = Array[int](m)\n\
    \        cap = Array[int](m)\n        rev = Array[int](m)\n        for u in range(n):\n\
    \            base = head[u]\n            row = graph[u]\n            for j in\
    \ range(len(row)):\n                edge = row[j]\n                idx = base\
    \ + j\n                # \u6B8B\u4F59\u5BB9\u91CF\u304C 0 \u306E\u8FBA\u306F\u884C\
    \u304D\u5148 v \u3092 ~v \u3068\u8A18\u9332\u3057\u3001BFS \u306F to \u3060\u3051\
    \u3092\u8D70\u67FB\u3059\u308B\u3002\n                to[idx] = edge.to if edge.cap\
    \ > 0 else ~edge.to\n                cap[idx] = edge.cap\n                rev[idx]\
    \ = head[edge.to] + edge.rev_idx\n\n        total_flow = 0\n        level = self.level.arr\n\
    \        it = self.it.arr\n        que = Array[int](n)\n        path = Array[int](n)\n\
    \        limit = Array[int](n)\n        sent = Array[int](n)\n        path[0]\
    \ = goal\n        targets = Array[int](len(graph[goal]))\n\n        while True:\n\
    \            # \u7D42\u70B9\u306B\u306F\u5165\u3089\u305A\u306B BFS\u3002\u7D42\
    \u70B9\u3078\u6D41\u305B\u308B\u8FBA\u3092\u59CB\u70B9\u304B\u3089\u306E\u8DDD\
    \u96E2\u9806\u306B\u96C6\u3081\u308B\u3002\n            for i in range(n):\n \
    \               level[i] = -1\n            level[start] = 0\n            que[0]\
    \ = start\n            front, tail, count = 0, 1, 0\n            while front <\
    \ tail:\n                v = que[front]\n                front += 1\n        \
    \        lv = level[v] + 1\n                for e in range(head[v], head[v + 1]):\n\
    \                    u = to[e]\n                    if u >= 0 and level[u] < 0:\n\
    \                        if u == goal:\n                            targets[count]\
    \ = e\n                            count += 1\n                        else:\n\
    \                            level[u] = lv\n                            que[tail]\
    \ = u\n                            tail += 1\n            if not count:\n    \
    \            break\n\n            # \u6700\u77ED\u5897\u52A0\u8DEF\u3092\u585E\
    \u3044\u3060\u5F8C\u3082\u3001\u540C\u3058\u5C64\u3092\u4F7F\u3063\u3066\u901A\
    \u308C\u308B\u9577\u3044\u7D4C\u8DEF\u306B\u6D41\u3059\u3002\n            # \u7D42\
    \u70B9\u4EE5\u5916\u3067\u306F\u5FC5\u305A 1 \u5C64\u305A\u3064\u623B\u308B\u305F\
    \u3081\u3001\u9006\u8FBA\u306F\u3053\u306E\u56DE\u306E\u63A2\u7D22\u306B\u5F71\
    \u97FF\u3057\u306A\u3044\u3002\n            for i in range(n):\n             \
    \   it[i] = head[i]\n            sent[0] = 0\n            for i in range(count):\n\
    \                # \u7D42\u70B9\u304B\u3089\u306E\u6700\u521D\u306E 1 \u8FBA\u3060\
    \u3051\u3092\u6307\u5B9A\u3057\u3001\u4EE5\u964D\u306F\u5C64\u306B\u6CBF\u3063\
    \u3066\u9006\u5411\u304D\u306B DFS\u3002\n                last = targets[i]\n\
    \                e = rev[last]\n                u = to[e]\n                v =\
    \ u if u >= 0 else ~u\n                if level[v] < 0:\n                    continue\n\
    \                it[goal] = e\n                sp = 1\n                path[1]\
    \ = v\n                limit[1] = cap[last]\n                sent[1] = 0\n   \
    \             while sp:\n                    v = path[sp]\n                  \
    \  rem = limit[sp] - sent[sp]\n                    if v == start:\n          \
    \              sent[sp] = limit[sp]\n                    elif rem:\n         \
    \               e, end = it[v], head[v + 1]\n                        lv = level[v]\
    \ - 1\n                        while e < end:\n                            u =\
    \ to[e]\n                            u = u if u >= 0 else ~u\n               \
    \             if level[u] == lv and to[rev[e]] >= 0:\n                       \
    \         break\n                            e += 1\n                        it[v]\
    \ = e\n                        if e < end:\n                            sp +=\
    \ 1\n                            path[sp] = u\n                            limit[sp]\
    \ = min(rem, cap[rev[e]])\n                            sent[sp] = 0\n        \
    \                    continue\n                        # \u3053\u308C\u4EE5\u4E0A\
    \u6D41\u305B\u306A\u3044\u9802\u70B9\u306F\u3053\u306E\u30D5\u30A7\u30FC\u30BA\
    \u306E\u63A2\u7D22\u5BFE\u8C61\u304B\u3089\u5916\u3059\u3002\n               \
    \         level[v] = -1\n\n                    pushed = sent[sp]\n           \
    \         sp -= 1\n                    parent = path[sp]\n                   \
    \ e = it[parent]\n                    r = rev[e]\n                    if pushed:\n\
    \                        # v \u2192 parent \u306B\u6D41\u3059\u3002\u5BB9\u91CF\
    \u306E\u5909\u5316\u306B\u5408\u308F\u305B\u3066\u4E21\u8FBA\u306E\u7B26\u53F7\
    \u3082\u66F4\u65B0\u3059\u308B\u3002\n                        cap[r] -= pushed\n\
    \                        cap[e] += pushed\n                        to[e] = v\n\
    \                        if cap[r] == 0:\n                            to[r] =\
    \ ~parent\n                        sent[sp] += pushed\n                    if\
    \ level[v] < 0 or cap[r] == 0:\n                        it[parent] = e + 1\n \
    \           total_flow += sent[0]\n\n        for u in range(n):\n            base\
    \ = head[u]\n            row = graph[u]\n            for j in range(len(row)):\n\
    \                row[j].cap = cap[base + j]\n        return total_flow\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/graph/maxflow.py
  requiredBy: []
  timestamp: '2026-12-26 10:05:07+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/graph/maxflow.py
layout: document
redirect_from:
- /library/algorithm_library/codon/graph/maxflow.py
- /library/algorithm_library/codon/graph/maxflow.py.html
title: algorithm_library/codon/graph/maxflow.py
---
