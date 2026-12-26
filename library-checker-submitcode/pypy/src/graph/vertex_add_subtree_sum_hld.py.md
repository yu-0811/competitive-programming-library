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
    - https://judge.yosupo.jp/problem/vertex_add_subtree_sum
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/vertex_add_subtree_sum\n# include:\
    \ algorithm_library/python/graph/LCA.py\n# include: algorithm_library/python/data_structure/BIT.py:BIT\n\
    \n\ndef main():\n    n, q = map(int, readline().split())\n    values = list(map(int,\
    \ readline().split()))\n    edges = ((p, v) for v, p in enumerate(map(int, readline().split()),\
    \ 1))\n    tree = LCA(n, edges)\n    bit = BIT([values[v] for v in tree.order])\n\
    \    ans = []\n    for _ in range(q):\n        query = list(map(int, readline().split()))\n\
    \        v = query[1]\n        if query[0] == 0:\n            bit.add(tree.tin[v],\
    \ query[2])\n        else:\n            l, r = tree.subtree_range(v)\n       \
    \     ans.append(bit.prod(l, r))\n    if ans:\n        sys.stdout.write(\"\\n\"\
    .join(map(str, ans)) + \"\\n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/pypy/src/graph/vertex_add_subtree_sum_hld.py
  requiredBy: []
  timestamp: '2026-12-26 10:29:02+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/pypy/src/graph/vertex_add_subtree_sum_hld.py
layout: document
redirect_from:
- /library/library-checker-submitcode/pypy/src/graph/vertex_add_subtree_sum_hld.py
- /library/library-checker-submitcode/pypy/src/graph/vertex_add_subtree_sum_hld.py.html
title: library-checker-submitcode/pypy/src/graph/vertex_add_subtree_sum_hld.py
---
