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
    \ algorithm_library/codon/graph/LCA.py\n# include: algorithm_library/codon/data_structure/BIT.py\n\
    \n\ndef main():\n    nq = ms()\n    n, q = nq[0], nq[1]\n    values = ms()\n \
    \   edges: list[tuple[int, int]] = []\n    for _ in range(n - 1):\n        uv\
    \ = ms()\n        edges.append((uv[0], uv[1]))\n    tree = LCA(n, edges, n - 1)\n\
    \    bit = BIT([values[v] for v in tree.order])\n    ans: list[int] = []\n   \
    \ for _ in range(q):\n        query = ms()\n        t, u, v = query[0], query[1],\
    \ query[2]\n        if t == 0:\n            bit.add(tree.tin[u], v)\n        else:\n\
    \            total = 0\n            for l, r in tree.path_segments(u, v):\n  \
    \              total += bit.prod(l, r)\n            ans.append(total)\n    if\
    \ ans:\n        sys.stdout.write(\"\\n\".join(str(x) for x in ans) + \"\\n\")\n\
    \n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/graph/vertex_add_path_sum_hld.py
  requiredBy: []
  timestamp: '2026-12-26 10:29:02+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/graph/vertex_add_path_sum_hld.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/graph/vertex_add_path_sum_hld.py
- /library/library-checker-submitcode/codon/graph/vertex_add_path_sum_hld.py.html
title: library-checker-submitcode/codon/graph/vertex_add_path_sum_hld.py
---
