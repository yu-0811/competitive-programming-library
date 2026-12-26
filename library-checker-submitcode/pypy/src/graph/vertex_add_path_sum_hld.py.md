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
    - https://judge.yosupo.jp/problem/vertex_add_path_sum
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/vertex_add_path_sum\n# include:\
    \ algorithm_library/python/graph/LCA.py\n# include: algorithm_library/python/data_structure/BIT.py:BIT\n\
    \n\ndef main():\n    n, q = map(int, readline().split())\n    values = list(map(int,\
    \ readline().split()))\n    edges = (map(int, readline().split()) for _ in range(n\
    \ - 1))\n    tree = LCA(n, edges, n - 1)\n    bit = BIT([values[v] for v in tree.order])\n\
    \    ans = []\n    for _ in range(q):\n        t, u, v = map(int, readline().split())\n\
    \        if t == 0:\n            bit.add(tree.tin[u], v)\n        else:\n    \
    \        total = 0\n            for l, r in tree.path_segments(u, v):\n      \
    \          total += bit.prod(l, r)\n            ans.append(total)\n    if ans:\n\
    \        sys.stdout.write(\"\\n\".join(map(str, ans)) + \"\\n\")\n\n\nif __name__\
    \ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/pypy/src/graph/vertex_add_path_sum_hld.py
  requiredBy: []
  timestamp: '2026-12-26 10:29:02+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/pypy/src/graph/vertex_add_path_sum_hld.py
layout: document
redirect_from:
- /library/library-checker-submitcode/pypy/src/graph/vertex_add_path_sum_hld.py
- /library/library-checker-submitcode/pypy/src/graph/vertex_add_path_sum_hld.py.html
title: library-checker-submitcode/pypy/src/graph/vertex_add_path_sum_hld.py
---
