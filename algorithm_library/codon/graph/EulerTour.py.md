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
  code: "def _euler_tour_bit_length(n: int) -> int:\n    return 64 - n.__ctlz__()\n\
    \n\nclass _EulerTourBIT:  # 1\u70B9\u52A0\u7B97\u533A\u9593\u548C\n    def __init__(self):\n\
    \        self.d: list[int] = []\n        self.n = 0\n\n    def _build(s, a):\n\
    \        d = s.d = a\n        n = s.n = len(d)\n        for i in range(n):\n \
    \           j = i | (i + 1)\n            if j < n:\n                d[j] += d[i]\n\
    \n    def add(s, p, x):\n        assert 0 <= p < s.n\n        d = s.d\n      \
    \  while p < s.n:\n            d[p] += x\n            p |= p + 1\n\n    def set(s,\
    \ p, x):\n        s.add(p, x - s.get(p))\n\n    def get(s, p):\n        return\
    \ s.prod(p, p + 1)\n\n    def prod0(s, r):\n        res = 0\n        while r:\n\
    \            res += s.d[r - 1]\n            r &= r - 1\n        return res\n\n\
    \    def prod(s, l, r):\n        assert 0 <= l <= r <= s.n\n        return s.prod0(r)\
    \ - s.prod0(l)\n\n\nclass EulerTour:\n    # \u4EFB\u610F\u306E\u9802\u70B9\u756A\
    \u53F7\u30FB\u6839\u30FB\u8FBA\u91CD\u307F\u3002\u9802\u70B9\u306F 0..N-1 \u307E\
    \u305F\u306F 1..N\u3002\n    def __init__(self, N):\n        self.N = N\n    \
    \    # \u6728\u306E\u5E73\u5747\u6B21\u6570\u306F 2 \u672A\u6E80\u3002\u5404\u96A3\
    \u63A5\u30EA\u30B9\u30C8\u306E\u521D\u671F\u5BB9\u91CF\u3092\u6291\u3048\u308B\
    \u3002\n        self.G = [List[tuple[int, int, int]](2) for _ in range(N + 1)]\n\
    \        self._in = [-1] * (N + 1)\n        self._out = [-1] * (N + 1)\n     \
    \   self.m = 0\n        self.vs: list[int] = []\n        self.ws: list[int] =\
    \ []\n        self.es: list[int] = []\n        self.depth: list[int] = []\n  \
    \      self.root = 0\n        self.fen = _EulerTourBIT()\n        self.parent_rank:\
    \ list[int] = []\n        self.mask: list[int] = []\n        self.lca_tab: list[list[int]]\
    \ = []\n        self.rank: list[int] = []\n        self.order: list[int] = []\n\
    \        self.has_fen = False\n        self.has_lca = False\n\n    def add_edge(s,\
    \ u, v, w):\n        s.m += 1\n        s.G[u].append((v, w, s.m))\n        s.G[v].append((u,\
    \ w, s.m))\n\n    def _build_fentree(s):\n        s.fen._build(s.ws[:])\n    \
    \    s.has_fen = True\n\n    def _build_lca(s):\n        s.has_lca = True\n  \
    \      # \u884C\u304D\u304C\u3051\u9806\u3067 u<v \u306A\u3089\u3001\u533A\u9593\
    \ (u,v] \u306E\u89AA\u306E\u6700\u5C0F\u9806\u4F4D\u304C LCA\u3002\n        #\
    \ \u884C\u304D\u304C\u3051\u306E\u76F4\u524D\u306B\u8A2A\u308C\u305F\u9802\u70B9\
    \u304C\u89AA\u306A\u306E\u3067\u3001\u5DE1\u56DE\u5217\u3092\u9806\u306B\u8AAD\
    \u3080\u3060\u3051\u3067\u3088\u3044\u3002\n        order = s.order = [s.root]\n\
    \        rank = s.rank = [0] * (s.N + 1)\n        a = s.parent_rank = List[int](s.N)\n\
    \        for i in range(1, len(s.vs)):\n            if s.es[i] > 0:\n        \
    \        v = s.vs[i]\n                rank[v] = len(order)\n                order.append(v)\n\
    \                a.append(rank[abs(s.vs[i - 1])])\n        n = len(a)\n      \
    \  # 64 \u8981\u7D20\u305A\u3064\u3001\u6700\u5C0F\u5024\u306E\u5019\u88DC\u3092\
    \u5358\u8ABF\u30B9\u30BF\u30C3\u30AF\u306B\u7A4D\u307F\u3001\u6DFB\u5B57\u3092\
    \u30D3\u30C3\u30C8\u96C6\u5408\u3067\u6B8B\u3059\u3002\n        masks = s.mask\
    \ = [0] * n\n        blocks = []\n        for base in range(0, n, 64):\n     \
    \       mask = 0\n            for i in range(base, min(base + 64, n)):\n     \
    \           while mask:\n                    j = 63 - mask.__ctlz__()\n      \
    \              if a[base + j] < a[i]:\n                        break\n       \
    \             mask ^= 1 << j\n                mask |= 1 << (i - base)\n      \
    \          masks[i] = mask\n            blocks.append(a[base + mask.__cttz__()])\n\
    \n        # Sparse Table \u306B\u306F\u30D6\u30ED\u30C3\u30AF\u3054\u3068\u306E\
    \u6700\u5C0F\u5024\u3060\u3051\u3092\u8F09\u305B\u308B\u3002\n        tab = s.lca_tab\
    \ = [blocks]\n        for k in range(_euler_tour_bit_length(len(blocks)) - 1):\n\
    \            prev = tab[-1]\n            row = prev[1 << k :]\n            for\
    \ i in range(len(row)):\n                if prev[i] < row[i]:\n              \
    \      row[i] = prev[i]\n            tab.append(row)\n\n    # vs/ws/es/depth \u3068\
    \ _in/_out\uFF08\u7D42\u4E86\u4F4D\u7F6E\u3092\u542B\u3080\uFF09\u3092\u69CB\u7BC9\
    \n    def build(s, root, lca=True, path_sum=True):\n        s.root = root\n  \
    \      s.has_fen = s.has_lca = False\n        s._in = [-1] * (s.N + 1)\n     \
    \   s._out = [-1] * (s.N + 1)\n        tin, tout = s._in, s._out\n        n =\
    \ sum(map(len, s.G)) + 1\n        s.vs, s.ws, s.es, s.depth = [0] * n, [0] * n,\
    \ [0] * n, [0] * n\n        vs, ws, es, depth = s.vs, s.ws, s.es, s.depth\n  \
    \      parent = [-1] * (s.N + 1)\n        stack = [root]\n        t, d = 0, -1\n\
    \        while stack:\n            v = stack.pop()\n            if v >= 0:\n \
    \               tin[v] = tout[v] = t\n                vs[t] = v\n            \
    \    d += 1\n                for u, w, i in s.G[v]:\n                    if u\
    \ == parent[v]:\n                        ws[t], es[t] = w, i\n               \
    \     else:\n                        parent[u] = v\n                        stack.append(~u)\n\
    \                        stack.append(u)\n            else:\n                child\
    \ = ~v\n                v = parent[child]\n                tout[v] = t\n     \
    \           vs[t] = -v\n                ws[t], es[t] = -ws[tin[child]], -es[tin[child]]\n\
    \                d -= 1\n            depth[t] = d\n            t += 1\n      \
    \  for a in (vs, ws, es, depth):\n            del a[t:]\n        if path_sum:\n\
    \            s._build_fentree()\n        if lca:\n            s._build_lca()\n\
    \n    def path_sum(s, u):\n        if not s.has_fen:\n            s._build_fentree()\n\
    \        return s.fen.prod0(s._in[u] + 1)\n\n    def lca(s, u, v):\n        if\
    \ s._in[u] > s._in[v]:\n            u, v = v, u\n        if s._in[v] <= s._out[u]:\n\
    \            return u\n        if not s.has_lca:\n            s._build_lca()\n\
    \        l, r = s.rank[u], s.rank[v] - 1\n        # \u4E21\u7AEF\u306E\u30D6\u30ED\
    \u30C3\u30AF\u306F\u533A\u9593\u5185\u306B\u6B8B\u308B\u5019\u88DC\u306E\u3046\
    \u3061\u3001\u6700\u4E0B\u4F4D\u30D3\u30C3\u30C8\u304C\u6700\u5C0F\u5024\u306E\
    \u4F4D\u7F6E\u3002\n        a, b = l >> 6, r >> 6\n        end = min(r, (a <<\
    \ 6) + 63)\n        candidates = s.mask[end] & (-1 << (l & 63))\n        best\
    \ = s.parent_rank[(a << 6) + candidates.__cttz__()]\n        if a < b:\n     \
    \       best = min(best, s.parent_rank[(b << 6) + s.mask[r].__cttz__()])\n   \
    \     if a + 1 < b:\n            k = _euler_tour_bit_length(b - a - 1) - 1\n \
    \           row = s.lca_tab[k]\n            best = min(best, row[a + 1], row[b\
    \ - (1 << k)])\n        return s.order[best]\n\n    def get_distance(s, u, v):\n\
    \        a = s.lca(u, v)\n        return s.path_sum(u) + s.path_sum(v) - 2 * s.path_sum(a)\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/graph/EulerTour.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/graph/EulerTour.py
layout: document
redirect_from:
- /library/algorithm_library/codon/graph/EulerTour.py
- /library/algorithm_library/codon/graph/EulerTour.py.html
title: algorithm_library/codon/graph/EulerTour.py
---
