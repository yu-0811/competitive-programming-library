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
    - https://judge.yosupo.jp/problem/bipartitematching
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/bipartitematching\n# include:\
    \ algorithm_library/codon/graph/maxflow.py\n\n\ndef main():\n    lrm = ms()\n\
    \    L, R, M = lrm[0], lrm[1], lrm[2]\n    source, sink = L + R, L + R + 1\n \
    \   flow = maximum_flow(L + R + 2)\n    edges: list[tuple[int, int, maxflow_edge]]\
    \ = []\n    for _ in range(M):\n        uv = ms()\n        u, v = uv[0], uv[1]\n\
    \        flow.add_edge(u, L + v, 1)\n        edges.append((u, v, flow.G[u][-1]))\n\
    \    for u in range(L):\n        flow.add_edge(source, u, 1)\n    for v in range(R):\n\
    \        flow.add_edge(L + v, sink, 1)\n    ans: list[str] = [str(flow.maxflow(source,\
    \ sink))]\n    for u, v, edge in edges:\n        if edge.cap == 0:\n         \
    \   ans.append(f\"{u} {v}\")\n    sys.stdout.write(\"\\n\".join(ans) + \"\\n\"\
    )\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/graph/bipartitematching.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/graph/bipartitematching.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/graph/bipartitematching.py
- /library/library-checker-submitcode/codon/graph/bipartitematching.py.html
title: library-checker-submitcode/codon/graph/bipartitematching.py
---
