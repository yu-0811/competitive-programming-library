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
  code: "# problem: https://judge.yosupo.jp/problem/shortest_path\n# include: algorithm_library/codon/graph/CSR.py\n\
    from heapq import heappop, heappush\n\n\ndef main():\n    nmst = ms()\n    n,\
    \ m, s, t = nmst[0], nmst[1], nmst[2], nmst[3]\n    g = Graph(n, m)\n    for _\
    \ in range(m):\n        e = ms()\n        g.add_edge(e[0], e[1], e[2])\n\n   \
    \ INF = 10**18\n    dist = [INF] * n\n    prev = [-1] * n\n    dist[s] = 0\n \
    \   hq = [(0, s)]\n    while hq:\n        d, u = heappop(hq)\n        if d > dist[u]:\n\
    \            continue\n        if u == t:\n            break\n        for v, c\
    \ in g.get_edges(u):\n            nd = d + c\n            if nd < dist[v]:\n \
    \               dist[v] = nd\n                prev[v] = u\n                heappush(hq,\
    \ (nd, v))\n\n    if dist[t] == INF:\n        sys.stdout.write(\"-1\\n\")\n  \
    \      return\n\n    path: list[int] = []\n    cur = t\n    while cur != -1:\n\
    \        path.append(cur)\n        cur = prev[cur]\n    path.reverse()\n    out:\
    \ list[str] = [f\"{dist[t]} {len(path) - 1}\"]\n    for i in range(len(path) -\
    \ 1):\n        out.append(f\"{path[i]} {path[i + 1]}\")\n    sys.stdout.write(\"\
    \\n\".join(out) + \"\\n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/graph/shortest_path.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/graph/shortest_path.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/graph/shortest_path.py
- /library/library-checker-submitcode/codon/graph/shortest_path.py.html
title: library-checker-submitcode/codon/graph/shortest_path.py
---
