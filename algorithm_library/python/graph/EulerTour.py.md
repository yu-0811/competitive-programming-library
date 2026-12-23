---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/python/data_structure/BIT.py
    title: algorithm_library/python/data_structure/BIT.py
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
  code: "from algorithm_library.python.data_structure.BIT import BIT\n\n\nclass EulerTour:\n\
    \    # \u4EFB\u610F\u306E\u9802\u70B9\u756A\u53F7\u30FB\u6839\u30FB\u8FBA\u91CD\
    \u307F\u3002\u9802\u70B9\u306F 0..N-1 \u307E\u305F\u306F 1..N\u3002\n    def __init__(s,\
    \ N):\n        s.N = N\n        s.G = [[] for _ in range(N + 1)]\n        s._in\
    \ = [-1] * (N + 1)\n        s._out = [-1] * (N + 1)\n        s.m = 0\n       \
    \ s.vs, s.ws, s.es, s.depth = [], [], [], []\n\n    def add_edge(s, u, v, w):\n\
    \        s.m += 1\n        s.G[u].append((v, w, s.m))\n        s.G[v].append((u,\
    \ w, s.m))\n\n    def _build_fentree(s):\n        s.fen = BIT(s.ws[:])\n\n   \
    \ def _build_lca(s):\n        # \u884C\u304D\u304C\u3051\u9806\u3067 u<v \u306A\
    \u3089\u3001\u533A\u9593 (u,v] \u306E\u89AA\u306E\u6700\u5C0F\u9806\u4F4D\u304C\
    \ LCA\u3002\n        # \u884C\u304D\u304C\u3051\u306E\u76F4\u524D\u306B\u8A2A\u308C\
    \u305F\u9802\u70B9\u304C\u89AA\u306A\u306E\u3067\u3001\u5DE1\u56DE\u5217\u3092\
    \u9806\u306B\u8AAD\u3080\u3060\u3051\u3067\u3088\u3044\u3002\n        order =\
    \ s.order = [s.root]\n        rank = s.rank = [0] * (s.N + 1)\n        a = s.parent_rank\
    \ = []\n        for i in range(1, len(s.vs)):\n            if s.es[i] > 0:\n \
    \               v = s.vs[i]\n                rank[v] = len(order)\n          \
    \      order.append(v)\n                a.append(rank[abs(s.vs[i - 1])])\n   \
    \     n = len(a)\n        # 16 \u8981\u7D20\u305A\u3064\u3001\u5DE6\u53F3\u306E\
    \u7AEF\u304B\u3089\u306E\u7D2F\u7A4D\u6700\u5C0F\u5024\u3092\u4FDD\u5B58\u3059\
    \u308B\u3002\n        pre, suf = a[:], a[:]\n        s.prefix_min, s.suffix_min\
    \ = pre, suf\n        blocks = []\n        for base in range(0, n, 16):\n    \
    \        end = min(base + 16, n)\n            for i in range(base + 1, end):\n\
    \                if pre[i - 1] < pre[i]:\n                    pre[i] = pre[i -\
    \ 1]\n            for i in range(end - 2, base - 1, -1):\n                if suf[i\
    \ + 1] < suf[i]:\n                    suf[i] = suf[i + 1]\n            blocks.append(suf[base])\n\
    \n        # Sparse Table \u306B\u306F\u30D6\u30ED\u30C3\u30AF\u3054\u3068\u306E\
    \u6700\u5C0F\u5024\u3060\u3051\u3092\u8F09\u305B\u308B\u3002\n        tab = s.lca_tab\
    \ = [blocks]\n        for k in range(len(blocks).bit_length() - 1):\n        \
    \    prev = tab[-1]\n            row = prev[1 << k :]\n            for i in range(len(row)):\n\
    \                if prev[i] < row[i]:\n                    row[i] = prev[i]\n\
    \            tab.append(row)\n\n    # vs/ws/es/depth \u3068 _in/_out\uFF08\u7D42\
    \u4E86\u4F4D\u7F6E\u3092\u542B\u3080\uFF09\u3092\u69CB\u7BC9\n    def build(s,\
    \ root, *, lca=True, path_sum=True):\n        s.root = root\n        s.fen = s.lca_tab\
    \ = None\n        s._in[:] = s._out[:] = [-1] * (s.N + 1)\n        tin, tout =\
    \ s._in, s._out\n        n = sum(map(len, s.G)) + 1\n        s.vs, s.ws, s.es,\
    \ s.depth = ([0] * n for _ in range(4))\n        vs, ws, es, depth = s.vs, s.ws,\
    \ s.es, s.depth\n        parent = [-1] * (s.N + 1)\n        stack = [root]\n \
    \       t, d = 0, -1\n        while stack:\n            v = stack.pop()\n    \
    \        if v >= 0:\n                tin[v] = tout[v] = t\n                vs[t]\
    \ = v\n                d += 1\n                for u, w, i in s.G[v]:\n      \
    \              if u == parent[v]:\n                        ws[t], es[t] = w, i\n\
    \                    else:\n                        parent[u] = v\n          \
    \              stack.append(~u)\n                        stack.append(u)\n   \
    \         else:\n                child = ~v\n                v = parent[child]\n\
    \                tout[v] = t\n                vs[t] = -v\n                ws[t],\
    \ es[t] = -ws[tin[child]], -es[tin[child]]\n                d -= 1\n         \
    \   depth[t] = d\n            t += 1\n        for a in (vs, ws, es, depth):\n\
    \            del a[t:]\n        if path_sum:\n            s._build_fentree()\n\
    \        if lca:\n            s._build_lca()\n\n    def path_sum(s, u):\n    \
    \    if s.fen is None:\n            s._build_fentree()\n        return s.fen.prod0(s._in[u]\
    \ + 1)\n\n    def lca(s, u, v):\n        if s._in[u] > s._in[v]:\n           \
    \ u, v = v, u\n        if s._in[v] <= s._out[u]:\n            return u\n     \
    \   if s.lca_tab is None:\n            s._build_lca()\n        l, r = s.rank[u],\
    \ s.rank[v] - 1\n        a, b = l >> 4, r >> 4\n        if a == b:\n         \
    \   # \u5358\u4E00\u306E\u30D6\u30ED\u30C3\u30AF\u5185\u306A\u3089\u6700\u5927\
    \ 16 \u8981\u7D20\u3002\n            best = s.parent_rank[l]\n            for\
    \ i in range(l + 1, r + 1):\n                if s.parent_rank[i] < best:\n   \
    \                 best = s.parent_rank[i]\n        else:\n            best = min(s.suffix_min[l],\
    \ s.prefix_min[r])\n        if a + 1 < b:\n            k = (b - a - 1).bit_length()\
    \ - 1\n            row = s.lca_tab[k]\n            best = min(best, row[a + 1],\
    \ row[b - (1 << k)])\n        return s.order[best]\n\n    def get_distance(s,\
    \ u, v):\n        a = s.lca(u, v)\n        return s.path_sum(u) + s.path_sum(v)\
    \ - 2 * s.path_sum(a)\n"
  dependsOn:
  - algorithm_library/python/data_structure/BIT.py
  isVerificationFile: false
  path: algorithm_library/python/graph/EulerTour.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/graph/EulerTour.py
layout: document
redirect_from:
- /library/algorithm_library/python/graph/EulerTour.py
- /library/algorithm_library/python/graph/EulerTour.py.html
title: algorithm_library/python/graph/EulerTour.py
---
