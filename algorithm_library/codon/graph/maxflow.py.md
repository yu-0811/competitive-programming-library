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
    \ N):\n        self.G: list[list[maxflow_edge]] = [[] for _ in range(N + 1)]\n\
    \        self.N = N\n        self.level = [-1] * (N + 1)\n        self.it = [0]\
    \ * (N + 1)\n\n    def add_edge(self, a, b, c):\n        self.G[a].append(maxflow_edge(b,\
    \ c, len(self.G[b]) + int(a == b)))\n        self.G[b].append(maxflow_edge(a,\
    \ 0, len(self.G[a]) - 1))  # \u9006\u5411\u304D\n\n    def maxflow(self, start,\
    \ goal):\n        assert start != goal\n        n = self.N + 1\n        graph\
    \ = self.G\n        # CSR \u5F62\u5F0F\u306E\u9023\u7D9A\u914D\u5217\u306B\u5C55\
    \u958B\u3057\u3066\u30AD\u30E3\u30C3\u30B7\u30E5\u52B9\u7387\u3092\u4E0A\u3052\
    \u3001\u6700\u5F8C\u306B\u6B8B\u4F59\u5BB9\u91CF\u3092\u66F8\u304D\u623B\u3059\
    \u3002\n        head = [0] * (n + 1)\n        for u in range(n):\n           \
    \ head[u + 1] = head[u] + len(graph[u])\n        m = head[n]\n        to = [0]\
    \ * m\n        cap = [0] * m\n        rev = [0] * m\n        for u in range(n):\n\
    \            base = head[u]\n            row = graph[u]\n            for j in\
    \ range(len(row)):\n                edge = row[j]\n                idx = base\
    \ + j\n                to[idx] = edge.to\n                cap[idx] = edge.cap\n\
    \                rev[idx] = head[edge.to] + edge.rev_idx\n\n        total_flow\
    \ = 0\n        flow_limit = 9223372036854775807\n        level = self.level\n\
    \        it = self.it\n        que = [0] * n\n        st_v = [0] * (n + 1)\n \
    \       st_e = [0] * (n + 1)\n        st_lim = [0] * (n + 1)\n        st_pushed\
    \ = [0] * (n + 1)\n\n        while True:\n            for i in range(n):\n   \
    \             level[i] = -1\n            level[start] = 0\n            que[0]\
    \ = start\n            qh = 0\n            qt = 1\n            while qh < qt:\n\
    \                v = que[qh]\n                qh += 1\n                if v ==\
    \ goal:\n                    break\n                lv = level[v] + 1\n      \
    \          for e in range(head[v], head[v + 1]):\n                    if cap[e]\
    \ > 0:\n                        u = to[e]\n                        if level[u]\
    \ == -1:\n                            level[u] = lv\n                        \
    \    que[qt] = u\n                            qt += 1\n            if level[goal]\
    \ == -1:\n                break\n\n            for i in range(n):\n          \
    \      it[i] = head[i]\n\n            # \u975E\u518D\u5E30\u3067\u30D6\u30ED\u30C3\
    \u30AD\u30F3\u30B0\u30D5\u30ED\u30FC\u3092\u307E\u3068\u3081\u3066\u6D41\u3059\
    \u3002\n            sp = 0\n            st_v[0] = start\n            st_lim[0]\
    \ = flow_limit\n            st_pushed[0] = 0\n            while sp >= 0:\n   \
    \             v = st_v[sp]\n                rem = st_lim[sp] - st_pushed[sp]\n\
    \                if v == goal:\n                    pushed = st_lim[sp]\n    \
    \                sp -= 1\n                    e = st_e[sp]\n                 \
    \   cap[e] -= pushed\n                    cap[rev[e]] += pushed\n            \
    \        st_pushed[sp] += pushed\n                    if cap[e] == 0:\n      \
    \                  it[st_v[sp]] = e + 1\n                    continue\n      \
    \          if rem == 0:\n                    pushed = st_pushed[sp]\n        \
    \            sp -= 1\n                    if sp >= 0:\n                      \
    \  e = st_e[sp]\n                        cap[e] -= pushed\n                  \
    \      cap[rev[e]] += pushed\n                        st_pushed[sp] += pushed\n\
    \                        if cap[e] == 0:\n                            it[st_v[sp]]\
    \ = e + 1\n                    continue\n                e = it[v]\n         \
    \       end_e = head[v + 1]\n                lv = level[v] + 1\n             \
    \   found = False\n                while e < end_e:\n                    if cap[e]\
    \ > 0 and level[to[e]] == lv:\n                        it[v] = e\n           \
    \             st_e[sp] = e\n                        sp += 1\n                \
    \        st_v[sp] = to[e]\n                        st_lim[sp] = rem if rem < cap[e]\
    \ else cap[e]\n                        st_pushed[sp] = 0\n                   \
    \     found = True\n                        break\n                    e += 1\n\
    \                if not found:\n                    it[v] = end_e\n          \
    \          level[v] = -1\n                    pushed = st_pushed[sp]\n       \
    \             sp -= 1\n                    if sp >= 0:\n                     \
    \   e = st_e[sp]\n                        if pushed > 0:\n                   \
    \         cap[e] -= pushed\n                            cap[rev[e]] += pushed\n\
    \                            st_pushed[sp] += pushed\n                       \
    \ it[st_v[sp]] = e + 1\n            total_flow += st_pushed[0]\n\n        for\
    \ u in range(n):\n            base = head[u]\n            row = graph[u]\n   \
    \         for j in range(len(row)):\n                row[j].cap = cap[base + j]\n\
    \        return total_flow\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/graph/maxflow.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/graph/maxflow.py
layout: document
redirect_from:
- /library/algorithm_library/codon/graph/maxflow.py
- /library/algorithm_library/codon/graph/maxflow.py.html
title: algorithm_library/codon/graph/maxflow.py
---
