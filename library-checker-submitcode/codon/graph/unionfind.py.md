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
    - https://judge.yosupo.jp/problem/unionfind
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/unionfind\n# include: algorithm_library/codon/graph/UnionFind.py\n\
    \n\ndef main():\n    nq = ms()\n    N, Q = nq[0], nq[1]\n    uf = UnionFind(N)\n\
    \    ans: list[str] = []\n    for _ in range(Q):\n        q = ms()\n        t,\
    \ u, v = q[0], q[1], q[2]\n        if t == 0:\n            uf.union(u, v)\n  \
    \      else:\n            ans.append(\"1\" if uf.isSame(u, v) else \"0\")\n  \
    \  if ans:\n        sys.stdout.write(\"\\n\".join(ans) + \"\\n\")\n\n\nif __name__\
    \ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/graph/unionfind.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/graph/unionfind.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/graph/unionfind.py
- /library/library-checker-submitcode/codon/graph/unionfind.py.html
title: library-checker-submitcode/codon/graph/unionfind.py
---
