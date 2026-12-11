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
  code: "# \u7121\u5411\u30B0\u30E9\u30D5\u30011-index\n\n\ndef WarshallFloyd(N: int,\
    \ G: list[list[tuple[int, int]]], inf: int = 10**18):\n    dist = [[inf] * (N\
    \ + 1) for _ in range(N + 1)]\n    for i in range(N + 1):\n        dist[i][i]\
    \ = 0\n    for i in range(1, N + 1):\n        for j, c in G[i]:\n            if\
    \ dist[i][j] > c:\n                dist[i][j] = c\n            if dist[j][i] >\
    \ c:\n                dist[j][i] = c\n\n    for k in range(1, N + 1):\n      \
    \  for i in range(1, N + 1):\n            if dist[i][k] == inf:\n            \
    \    continue\n            for j in range(1, N + 1):\n                if dist[k][j]\
    \ == inf:\n                    continue\n                if dist[i][j] > dist[i][k]\
    \ + dist[k][j]:\n                    dist[i][j] = dist[i][k] + dist[k][j]\n\n\
    \    return dist\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/graph/WarshallFloyd.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/graph/WarshallFloyd.py
layout: document
redirect_from:
- /library/algorithm_library/codon/graph/WarshallFloyd.py
- /library/algorithm_library/codon/graph/WarshallFloyd.py.html
title: algorithm_library/codon/graph/WarshallFloyd.py
---
