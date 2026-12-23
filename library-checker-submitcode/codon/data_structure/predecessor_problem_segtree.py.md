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
    - https://judge.yosupo.jp/problem/predecessor_problem
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/predecessor_problem\n# include:\
    \ algorithm_library/codon/data_structure/Segtree.py\n\n\ndef add(a: int, b: int)\
    \ -> int:\n    return a + b\n\n\ndef is_zero(x: int) -> bool:\n    return x ==\
    \ 0\n\n\ndef main():\n    nq = ms()\n    N, Q = nq[0], nq[1]\n    s = input()\n\
    \    v = [0] * N\n    for i in range(N):\n        if s[i] == \"1\":\n        \
    \    v[i] = 1\n    tree = segtree(v, add, 0)\n    ans: list[str] = []\n    for\
    \ _ in range(Q):\n        q = ms()\n        t, k = q[0], q[1]\n        if t <\
    \ 2:\n            tree.set(k, 1 - t)\n        elif t == 2:\n            ans.append(str(tree.get(k)))\n\
    \        elif t == 3:\n            x = tree.max_right(k, is_zero)\n          \
    \  ans.append(str(x if x < N else -1))\n        else:\n            ans.append(str(tree.min_left(k\
    \ + 1, is_zero) - 1))\n    if ans:\n        sys.stdout.write(\"\\n\".join(ans)\
    \ + \"\\n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/data_structure/predecessor_problem_segtree.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/data_structure/predecessor_problem_segtree.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/data_structure/predecessor_problem_segtree.py
- /library/library-checker-submitcode/codon/data_structure/predecessor_problem_segtree.py.html
title: library-checker-submitcode/codon/data_structure/predecessor_problem_segtree.py
---
