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
    - https://judge.yosupo.jp/problem/lca
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/lca\n# include: algorithm_library/codon/graph/EulerTour.py\n\
    \n\ndef main():\n    nq = ms()\n    N, Q = nq[0], nq[1]\n    tree = EulerTour(N)\n\
    \    ps = ms()\n    for i in range(N - 1):\n        tree.add_edge(ps[i], i + 1,\
    \ 1)\n    tree.build(0, path_sum=False)\n    ans = [0] * Q\n    for i in range(Q):\n\
    \        uv = ms()\n        ans[i] = tree.lca(uv[0], uv[1])\n    if ans:\n   \
    \     sys.stdout.write(\"\\n\".join(str(x) for x in ans) + \"\\n\")\n\n\nif __name__\
    \ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/graph/lca_euler_tour.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/graph/lca_euler_tour.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/graph/lca_euler_tour.py
- /library/library-checker-submitcode/codon/graph/lca_euler_tour.py.html
title: library-checker-submitcode/codon/graph/lca_euler_tour.py
---
