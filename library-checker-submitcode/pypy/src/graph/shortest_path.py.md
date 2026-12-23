---
data:
  _extendedDependsOn: []
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: py
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/shortest_path
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/shortest_path\n# include: algorithm_library/python/graph/CSR.py\n\
    \n\ndef main():\n    n, m, s, t = map(int, readline().split())\n    g = Graph(n,\
    \ m)\n    for _ in range(m):\n        u, v, c = map(int, readline().split())\n\
    \        g.add_edge(u, v, c)\n\n    INF = 10**18\n    dist = [INF] * n\n    prev\
    \ = [-1] * n\n    dist[s] = 0\n    hq = [(0, s)]\n    while hq:\n        d, u\
    \ = heappop(hq)\n        if d > dist[u]:\n            continue\n        if u ==\
    \ t:\n            break\n        for v, c in g.get_edges(u):\n            nd =\
    \ d + c\n            if nd < dist[v]:\n                dist[v] = nd\n        \
    \        prev[v] = u\n                heappush(hq, (nd, v))\n\n    if dist[t]\
    \ == INF:\n        print(-1)\n        return\n\n    path = []\n    cur = t\n \
    \   while cur != -1:\n        path.append(cur)\n        cur = prev[cur]\n    path.reverse()\n\
    \    out = [f\"{dist[t]} {len(path) - 1}\"]\n    for i in range(len(path) - 1):\n\
    \        out.append(f\"{path[i]} {path[i + 1]}\")\n    print(\"\\n\".join(out))\n\
    \n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/pypy/src/graph/shortest_path.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/pypy/src/graph/shortest_path.py
layout: document
redirect_from:
- /library/library-checker-submitcode/pypy/src/graph/shortest_path.py
- /library/library-checker-submitcode/pypy/src/graph/shortest_path.py.html
title: library-checker-submitcode/pypy/src/graph/shortest_path.py
---
