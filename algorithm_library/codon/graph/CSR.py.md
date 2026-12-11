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
  code: "# 0 <= u, v < n\u3002\u59CB\u70B9\u3054\u3068\u306E\u8FBA\u306F\u5165\u529B\
    \u9806\u3092\u4FDD\u3064\u3002\ndef csr(n: int, edges):\n    start = [0] * (n\
    \ + 1)\n    for u, _ in edges:\n        start[u + 1] += 1\n    for u in range(n):\n\
    \        start[u + 1] += start[u]\n    cursor = start[:]\n    to = [0] * len(edges)\n\
    \    for u, v in edges:\n        to[cursor[u]] = v\n        cursor[u] += 1\n \
    \   return start, to\n\n\nclass Graph:\n    # m \u672C\u306E\u8FBA\u3092\u8FFD\
    \u52A0\u3057\u305F\u5F8C\u3001\u96A3\u63A5\u5148\u3068\u30B3\u30B9\u30C8\u306E\
    \u7D44\u3092 get_edges \u3067\u53D6\u5F97\u3067\u304D\u308B\u3002\n    def __init__(self,\
    \ n: int, m: int):\n        self.n = n\n        self.start = [0] * (n + 1)\n \
    \       self.buf: list[tuple[int, int, int]] = []\n        self.endList = [(0,\
    \ 0)] * m\n\n    def add_edge(s, u: int, v: int, cost: int = 1):\n        s.buf.append((u,\
    \ v, cost))\n        if len(s.buf) == len(s.endList):\n            s.build()\n\
    \n    def build(s):\n        start = [0] * (s.n + 1)\n        for u, _, _ in s.buf:\n\
    \            start[u + 1] += 1\n        for u in range(s.n):\n            start[u\
    \ + 1] += start[u]\n        s.start = start\n        cursor = start[:]\n     \
    \   for u, v, cost in s.buf:\n            s.endList[cursor[u]] = (v, cost)\n \
    \           cursor[u] += 1\n\n    def get_edges(s, u: int):\n        return s.endList[s.start[u]:s.start[u\
    \ + 1]]\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/graph/CSR.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/graph/CSR.py
layout: document
redirect_from:
- /library/algorithm_library/codon/graph/CSR.py
- /library/algorithm_library/codon/graph/CSR.py.html
title: algorithm_library/codon/graph/CSR.py
---
