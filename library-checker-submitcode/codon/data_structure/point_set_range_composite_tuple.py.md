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
    - https://judge.yosupo.jp/problem/point_set_range_composite
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/point_set_range_composite\n# include:\
    \ algorithm_library/codon/data_structure/TupleSegtree.py\n\n\ndef compose(left:\
    \ tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:\n    a, b = left\n\
    \    c, d = right\n    return a * c % mod, (b * c + d) % mod\n\n\ndef main():\n\
    \    nq = ms()\n    N, Q = nq[0], nq[1]\n    functions: list[tuple[int, int]]\
    \ = []\n    for _ in range(N):\n        ab = ms()\n        functions.append((ab[0],\
    \ ab[1]))\n    tree = TupleSegtree(functions, compose, (1, 0), Columns2)\n   \
    \ ans: list[str] = []\n    for _ in range(Q):\n        q = ms()\n        if q[0]\
    \ == 0:\n            tree.set(q[1], (q[2], q[3]))\n        else:\n           \
    \ l, r, x = q[1], q[2], q[3]\n            a, b = tree.prod(l, r)\n           \
    \ ans.append(str((a * x + b) % mod))\n    if ans:\n        sys.stdout.write(\"\
    \\n\".join(ans) + \"\\n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/data_structure/point_set_range_composite_tuple.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/data_structure/point_set_range_composite_tuple.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/data_structure/point_set_range_composite_tuple.py
- /library/library-checker-submitcode/codon/data_structure/point_set_range_composite_tuple.py.html
title: library-checker-submitcode/codon/data_structure/point_set_range_composite_tuple.py
---
