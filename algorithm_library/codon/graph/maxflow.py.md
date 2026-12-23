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
    \ + j\n                to[idx] = edge.to\n                cap[idx] = edge.cap\n\
    \                rev[idx] = head[edge.to] + edge.rev_idx\n\n        total_flow\
    \ = 0\n        level = self.level.arr\n        it = self.it.arr\n        que =\
    \ Array[int](n)\n        path = Array[int](n)\n        limit = Array[int](n)\n\
    \        sent = Array[int](n)\n        path[0] = goal\n        limit[0] = 9223372036854775807\n\
    \n        while True:\n            for i in range(n):\n                level[i]\
    \ = -1\n            level[start] = 0\n            que[0] = start\n           \
    \ front, tail = 0, 1\n            # goal \u306E\u767A\u898B\u6642\u70B9\u3067\u3001\
    \u305D\u306E\u76F4\u524D\u306E\u5C64\u307E\u3067\u306F\u3059\u3079\u3066\u767A\
    \u898B\u6E08\u307F\u3002\n            while front < tail and level[goal] < 0:\n\
    \                v = que[front]\n                front += 1\n                lv\
    \ = level[v] + 1\n                for e in range(head[v], head[v + 1]):\n    \
    \                if cap[e] > 0:\n                        u = to[e]\n         \
    \               if level[u] < 0:\n                            level[u] = lv\n\
    \                            if u == goal:\n                                break\n\
    \                            que[tail] = u\n                            tail +=\
    \ 1\n            if level[goal] < 0:\n                break\n\n            # goal\
    \ \u304B\u3089\u5C64\u3092\u4E00\u3064\u305A\u3064\u623B\u308A\u3001\u6700\u77ED\
    \u8DEF\u4E0A\u3067\u6D41\u305B\u308B\u91CF\u3092\u307E\u3068\u3081\u3066\u6C42\
    \u3081\u308B\u3002\n            for i in range(n):\n                it[i] = head[i]\n\
    \            sp = 0\n            sent[0] = 0\n            while sp >= 0:\n   \
    \             v = path[sp]\n                rem = limit[sp] - sent[sp]\n     \
    \           if v == start:\n                    sent[sp] = limit[sp]\n       \
    \         elif rem:\n                    e, end = it[v], head[v + 1]\n       \
    \             lv = level[v] - 1\n                    while e < end and (level[to[e]]\
    \ != lv or cap[rev[e]] <= 0):\n                        e += 1\n              \
    \      it[v] = e\n                    if e < end:\n                        sp\
    \ += 1\n                        path[sp] = to[e]\n                        limit[sp]\
    \ = min(rem, cap[rev[e]])\n                        sent[sp] = 0\n            \
    \            continue\n                    # \u3053\u308C\u4EE5\u4E0A\u6D41\u305B\
    \u306A\u3044\u9802\u70B9\u306F\u3053\u306E\u30D5\u30A7\u30FC\u30BA\u306E\u63A2\
    \u7D22\u5BFE\u8C61\u304B\u3089\u5916\u3059\u3002\n                    level[v]\
    \ = -1\n\n                pushed = sent[sp]\n                sp -= 1\n       \
    \         if sp >= 0:\n                    parent = path[sp]\n               \
    \     e = it[parent]\n                    if pushed:\n                       \
    \ cap[rev[e]] -= pushed\n                        cap[e] += pushed\n          \
    \              sent[sp] += pushed\n                    if level[v] < 0 or cap[rev[e]]\
    \ == 0:\n                        it[parent] = e + 1\n            total_flow +=\
    \ sent[0]\n\n        for u in range(n):\n            base = head[u]\n        \
    \    row = graph[u]\n            for j in range(len(row)):\n                row[j].cap\
    \ = cap[base + j]\n        return total_flow\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/graph/maxflow.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/graph/maxflow.py
layout: document
redirect_from:
- /library/algorithm_library/codon/graph/maxflow.py
- /library/algorithm_library/codon/graph/maxflow.py.html
title: algorithm_library/codon/graph/maxflow.py
---
