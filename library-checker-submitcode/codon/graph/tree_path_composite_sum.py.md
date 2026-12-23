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
    - https://judge.yosupo.jp/problem/tree_path_composite_sum
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/tree_path_composite_sum\n# include:\
    \ algorithm_library/codon/graph/Rerooting.py\n\n\ndef main():\n    N = ii()\n\
    \    values = ms()\n    g: list[list[tuple[int, tuple[int, int]]]] = [[] for _\
    \ in range(N)]\n    for _ in range(N - 1):\n        e = ms()\n        u, v, b,\
    \ c = e[0], e[1], e[2], e[3]\n        g[u].append((v, (b, c)))\n        g[v].append((u,\
    \ (b, c)))\n\n    def merge(a: tuple[int, int], b: tuple[int, int]) -> tuple[int,\
    \ int]:\n        return (a[0] + b[0]) % mod, a[1] + b[1]\n\n    def add_vertex(x:\
    \ tuple[int, int], v: int) -> tuple[int, int]:\n        return (x[0] + values[v])\
    \ % mod, x[1] + 1\n\n    def add_edge(x: tuple[int, int], weight: tuple[int, int])\
    \ -> tuple[int, int]:\n        return (weight[0] * x[0] + weight[1] * x[1]) %\
    \ mod, x[1]\n\n    ans = rerooting(g, (0, 0), merge, add_vertex, add_edge, return_subtrees=False)\n\
    \    sys.stdout.write(\" \".join(str(x[0]) for x in ans) + \"\\n\")\n\n\nif __name__\
    \ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/graph/tree_path_composite_sum.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/graph/tree_path_composite_sum.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/graph/tree_path_composite_sum.py
- /library/library-checker-submitcode/codon/graph/tree_path_composite_sum.py.html
title: library-checker-submitcode/codon/graph/tree_path_composite_sum.py
---
