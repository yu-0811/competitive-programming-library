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
    - https://judge.yosupo.jp/problem/jump_on_tree
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/jump_on_tree\n# include: algorithm_library/codon/graph/LCA.py\n\
    # include: algorithm_library/codon/techniques/Doubling.py\n\n\ndef main():\n \
    \   nq = ms()\n    N, Q = nq[0], nq[1]\n    edges: list[tuple[int, int]] = []\n\
    \    for _ in range(N - 1):\n        uv = ms()\n        edges.append((uv[0], uv[1]))\n\
    \    tree = LCA(N, edges)\n    # Build the jump table through Doubling.py as well\
    \ as testing LCA.py.\n    nxt = [max(0, parent) for parent in tree.par[:N]]\n\
    \    dp = doubling(nxt, N - 1)\n    ans: list[str] = []\n    for _ in range(Q):\n\
    \        uvk = ms()\n        u, v, k = uvk[0], uvk[1], uvk[2]\n        ancestor\
    \ = tree.lca(u, v)\n        up = tree.dep[u] - tree.dep[ancestor]\n        distance\
    \ = up + tree.dep[v] - tree.dep[ancestor]\n        if k > distance:\n        \
    \    ans.append(\"-1\")\n        elif k <= up:\n            ans.append(str(query(dp,\
    \ u, k)))\n        else:\n            ans.append(str(query(dp, v, distance - k)))\n\
    \    if ans:\n        sys.stdout.write(\"\\n\".join(ans) + \"\\n\")\n\n\nif __name__\
    \ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/graph/jump_on_tree.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/graph/jump_on_tree.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/graph/jump_on_tree.py
- /library/library-checker-submitcode/codon/graph/jump_on_tree.py.html
title: library-checker-submitcode/codon/graph/jump_on_tree.py
---
