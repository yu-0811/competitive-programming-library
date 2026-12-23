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
    \ algorithm_library/codon/data_structure/BIT.py\n\n\ndef main():\n    nq = ms()\n\
    \    N, Q = nq[0], nq[1]\n    raw = input()\n    T: list[u8] = [u8(1) if raw[i]\
    \ == \"1\" else u8(0) for i in range(N)]\n    bit = RangeAddBIT(N)\n    l = 0\n\
    \    for r in range(N + 1):\n        if r == N or T[r] == u8(0):\n           \
    \ if l < r:\n                bit.rangeadd(l, r, 1)\n            l = r + 1\n  \
    \  ans: list[str] = []\n    for _ in range(Q):\n        q = ms()\n        t, k\
    \ = q[0], q[1]\n        if t < 2:\n            value = 1 - t\n            if int(T[k])\
    \ != value:\n                bit.rangeadd(k, k + 1, 2 * value - 1)\n         \
    \       T[k] = u8(value)\n        elif t == 2:\n            ans.append(\"1\" if\
    \ T[k] != u8(0) else \"0\")\n        elif t == 3:\n            x = bit.lower_bound(bit._sum(k)\
    \ + 1)\n            ans.append(str(x if x < N else -1))\n        else:\n     \
    \       w = bit._sum(k + 1)\n            ans.append(str(bit.lower_bound(w) if\
    \ w else -1))\n    if ans:\n        sys.stdout.write(\"\\n\".join(ans) + \"\\\
    n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/data_structure/predecessor_problem_bit.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/data_structure/predecessor_problem_bit.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/data_structure/predecessor_problem_bit.py
- /library/library-checker-submitcode/codon/data_structure/predecessor_problem_bit.py.html
title: library-checker-submitcode/codon/data_structure/predecessor_problem_bit.py
---
