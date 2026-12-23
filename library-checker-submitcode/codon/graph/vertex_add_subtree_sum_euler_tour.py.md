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
    \ algorithm_library/codon/graph/EulerTourOrder.py\n# include: algorithm_library/codon/data_structure/BIT.py\n\
    \n\ndef main():\n    nq = ms()\n    n, q = nq[0], nq[1]\n    values = ms()\n \
    \   G: list[list[int]] = [[] for _ in range(n)]\n    # \u756A\u53F7\u3092\u53CD\
    \u8EE2\u3057\u3001\u89AA\u756A\u53F7\u306E\u5927\u5C0F\u3084\u6839\u304C 0 \u3067\
    \u3042\u308B\u3053\u3068\u306B\u4F9D\u5B58\u305B\u305A\u4F7F\u3046\u3002\n   \
    \ ps = ms()\n    for i in range(n - 1):\n        u, v = n - 1 - ps[i], n - 1 -\
    \ (i + 1)\n        G[u].append(v)\n        G[v].append(u)\n    tin, tout, order\
    \ = euler_tour(G, n - 1)\n    bit = BIT([values[n - 1 - v] for v in order])\n\
    \    ans: list[int] = []\n    for _ in range(q):\n        query = ms()\n     \
    \   v = n - 1 - query[1]\n        if query[0] == 0:\n            bit.add(tin[v],\
    \ query[2])\n        else:\n            ans.append(bit.prod(tin[v], tout[v]))\n\
    \    if ans:\n        sys.stdout.write(\"\\n\".join(str(x) for x in ans) + \"\\\
    n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/graph/vertex_add_subtree_sum_euler_tour.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/graph/vertex_add_subtree_sum_euler_tour.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/graph/vertex_add_subtree_sum_euler_tour.py
- /library/library-checker-submitcode/codon/graph/vertex_add_subtree_sum_euler_tour.py.html
title: library-checker-submitcode/codon/graph/vertex_add_subtree_sum_euler_tour.py
---
