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
  code: "def functional_graph_cycles(G: list[list[int]]) -> list[list[int]]:\n   \
    \ \"\"\"\u5404\u9802\u70B9\u306E\u51FA\u6B21\u6570\u304C 1 \u306E\u6709\u5411\u30B0\
    \u30E9\u30D5\u306E\u5168\u9589\u8DEF\u3092 O(N) \u3067\u5217\u6319\u3059\u308B\
    \u3002\n\n    G \u306F 0 \u59CB\u307E\u308A\u306E\u96A3\u63A5\u30EA\u30B9\u30C8\
    \u3067\u3001G[v][0] \u304C\u9802\u70B9 v \u306E\u884C\u304D\u5148\u3002\n    \u5404\
    \u9589\u8DEF\u306F\u8FBA\u306E\u5411\u304D\u306B\u6CBF\u3063\u305F\u9802\u70B9\
    \u5217\u3067\u3001\u672B\u5C3E\u306B\n    \u59CB\u70B9\u3092\u91CD\u306D\u306A\
    \u3044\u3002\u81EA\u5DF1\u30EB\u30FC\u30D7\u306F [v] \u3068\u3057\u3066\u8FD4\u3059\
    \u3002\n    \"\"\"\n    seen = [-1] * len(G)\n    cycles = []\n    for start in\
    \ range(len(G)):\n        if seen[start] != -1:\n            continue\n      \
    \  v = start\n        while seen[v] == -1:\n            seen[v] = start\n    \
    \        v = G[v][0]\n\n        # \u4ECA\u56DE\u306E\u63A2\u7D22\u3067\u8A2A\u308C\
    \u305F\u9802\u70B9\u306B\u623B\u3063\u305F\u3068\u304D\u3060\u3051\u3001\u65B0\
    \u3057\u3044\u9589\u8DEF\u304C\u3042\u308B\u3002\n        if seen[v] == start:\n\
    \            cycle = [v]\n            u = G[v][0]\n            while u != v:\n\
    \                cycle.append(u)\n                u = G[u][0]\n            cycles.append(cycle)\n\
    \    return cycles\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/python/graph/functional_graph.py
  requiredBy: []
  timestamp: '2026-12-22 17:25:07+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/graph/functional_graph.py
layout: document
redirect_from:
- /library/algorithm_library/python/graph/functional_graph.py
- /library/algorithm_library/python/graph/functional_graph.py.html
title: algorithm_library/python/graph/functional_graph.py
---
