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
    - https://judge.yosupo.jp/problem/unionfind_with_potential
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/unionfind_with_potential\n# include:\
    \ algorithm_library/codon/graph/PotentialUnionFind.py\n\n\ndef main():\n    nq\
    \ = ms()\n    N, Q = nq[0], nq[1]\n    uf = PotentialUnionFind(N)\n    ans: list[str]\
    \ = []\n    for _ in range(Q):\n        q = ms()\n        t, u, v = q[0], q[1],\
    \ q[2]\n        # Library Checker asks for a[u] - a[v]; dist(x, y) returns a[y]\
    \ - a[x].\n        distance = uf.dist(v, u)\n        if t == 0:\n            x\
    \ = q[3]\n            if distance == uf.inf:\n                uf.union(v, u, x)\n\
    \                ans.append(\"1\")\n            else:\n                d = distance\
    \ % mod\n                if d < 0:\n                    d += mod\n           \
    \     ans.append(\"1\" if d == x else \"0\")\n        else:\n            if distance\
    \ == uf.inf:\n                ans.append(\"-1\")\n            else:\n        \
    \        d = distance % mod\n                if d < 0:\n                    d\
    \ += mod\n                ans.append(str(d))\n    if ans:\n        sys.stdout.write(\"\
    \\n\".join(ans) + \"\\n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/graph/unionfind_with_potential.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/graph/unionfind_with_potential.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/graph/unionfind_with_potential.py
- /library/library-checker-submitcode/codon/graph/unionfind_with_potential.py.html
title: library-checker-submitcode/codon/graph/unionfind_with_potential.py
---
