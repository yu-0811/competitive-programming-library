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
    - https://judge.yosupo.jp/problem/range_affine_range_sum
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/range_affine_range_sum\n# include:\
    \ algorithm_library/codon/data_structure/TupleSegtree.py\n# include: algorithm_library/codon/data_structure/TupleLazySegtree.py\n\
    \n\ndef combine(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:\n\
    \    return (left[0] + right[0]) % mod, left[1] + right[1]\n\n\ndef mapping(f:\
    \ tuple[int, int], value: tuple[int, int]) -> tuple[int, int]:\n    a, b = f\n\
    \    total, length = value\n    return (a * total + b * length) % mod, length\n\
    \n\ndef composition(f: tuple[int, int], g: tuple[int, int]) -> tuple[int, int]:\n\
    \    a, b = f\n    c, d = g\n    return a * c % mod, (a * d + b) % mod\n\n\ndef\
    \ main():\n    nq = ms()\n    Q = nq[1]\n    values = [(a, 1) for a in ms()]\n\
    \    tree = TupleLazySegtree(\n        values,\n        combine,\n        (0,\
    \ 0),\n        mapping,\n        composition,\n        (1, 0),\n        Columns2,\n\
    \        Columns2,\n    )\n    ans: list[str] = []\n    for _ in range(Q):\n \
    \       q = ms()\n        if q[0] == 0:\n            tree.apply(q[1], q[2], (q[3],\
    \ q[4]))\n        else:\n            ans.append(str(tree.prod(q[1], q[2])[0]))\n\
    \    if ans:\n        sys.stdout.write(\"\\n\".join(ans) + \"\\n\")\n\n\nif __name__\
    \ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/data_structure/range_affine_range_sum_tuple.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/data_structure/range_affine_range_sum_tuple.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/data_structure/range_affine_range_sum_tuple.py
- /library/library-checker-submitcode/codon/data_structure/range_affine_range_sum_tuple.py.html
title: library-checker-submitcode/codon/data_structure/range_affine_range_sum_tuple.py
---
