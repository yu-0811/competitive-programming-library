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
    - https://judge.yosupo.jp/problem/bipartite_independent_set
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/bipartite_independent_set\n# include:\
    \ algorithm_library/codon/graph/hopcroft_karp.py\n\n\ndef main():\n    lrm = ms()\n\
    \    l, r, m = lrm[0], lrm[1], lrm[2]\n    g: list[list[int]] = [[] for _ in range(l)]\n\
    \    for _ in range(m):\n        ab = ms()\n        g[ab[0]].append(ab[1])\n\n\
    \    match_l = hopcroft_karp(g, r)\n    match_r = [-1] * r\n    for u, v in enumerate(match_l):\n\
    \        if v >= 0:\n            match_r[v] = u\n\n    vis_l = [False] * l\n \
    \   vis_r = [False] * r\n    stack: list[int] = []\n    for u in range(l):\n \
    \       if match_l[u] == -1:\n            vis_l[u] = True\n            stack.append(u)\n\
    \n    while stack:\n        u = stack.pop()\n        for v in g[u]:\n        \
    \    if not vis_r[v]:\n                vis_r[v] = True\n                nu = match_r[v]\n\
    \                if nu != -1 and not vis_l[nu]:\n                    vis_l[nu]\
    \ = True\n                    stack.append(nu)\n\n    ans: list[str] = [str(u)\
    \ for u in range(l) if vis_l[u]]\n    for v in range(r):\n        if not vis_r[v]:\n\
    \            ans.append(str(l + v))\n    sys.stdout.write(f\"{len(ans)}\\n\")\n\
    \    sys.stdout.write(\" \".join(ans) + \"\\n\")\n\n\nif __name__ == \"__main__\"\
    :\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/graph/bipartite_independent_set.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/graph/bipartite_independent_set.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/graph/bipartite_independent_set.py
- /library/library-checker-submitcode/codon/graph/bipartite_independent_set.py.html
title: library-checker-submitcode/codon/graph/bipartite_independent_set.py
---
